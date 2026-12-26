
@Library('wealth-management-lib') _

pipeline {
    agent any

    options {
        timeout(time: 10, unit: 'MINUTES')

        buildDiscarder(
            logRotator(
                numToKeepStr: '10',
                artifactNumToKeepStr: '5'
            )
        )
    }

    environment {
        APP_NAME = 'Wealth-Management-Platform'
        DOCKER_CONTAINER = 'wealth-auto-deploy'
    }

    parameters {
        choice(
            name: 'ENVIRONMENT',
            choices: ['DEV', 'QA', 'PRODUCTION'],
            description: 'Select deployment environment'
        )

        string(
            name: 'APP_VERSION',
            defaultValue: '1.0',
            description: 'Enter application version'
        )
    }

    stages {
        stage('Build') {
            steps {
                echo "Building ${env.APP_NAME}"
                echo "Build Number: ${env.BUILD_NUMBER}"
                echo "Selected Environment: ${params.ENVIRONMENT}"
                echo "Application Version: ${params.APP_VERSION}"

                welcomeMessage('Wealth Management Platform')
            }
        }

        stage('Parallel Checks') {
            parallel {
                stage('Credentials Test') {
                    steps {
                        withCredentials([
                            string(
                                credentialsId: 'wm-api-token',
                                variable: 'WM_API_TOKEN'
                            )
                        ]) {
                            bat 'if defined WM_API_TOKEN (echo Credential is available) else (echo Credential is missing & exit /b 1)'
                        }
                    }
                }

                stage('Test') {
                    steps {
                        bat '''
                            if not exist reports mkdir reports
                            py -m pytest tests\\test_app.py -v --junitxml=reports\\pytest-results.xml
                        '''
                    }
                }

                stage('Docker Check') {
                    steps {
                        bat 'docker version'
                    }
                }
            }
        }

        stage('Error Handling Demo') {
            steps {
                script {
                    try {
                        bat 'exit /b 1'
                    } catch (err) {
                        echo 'Command failed, but error was caught successfully.'
                        echo 'Pipeline continued after handling the error.'
                    }
                }
            }
        }

        stage('CatchError Demo') {
            steps {
                catchError(
                    buildResult: 'SUCCESS',
                    stageResult: 'FAILURE'
                ) {
                    bat 'exit /b 1'
                }

                echo 'Pipeline continued after catchError.'
            }
        }

        stage('Trivy Availability Check') {
            steps {
                bat '''
                    if exist "C:\\AWS-DevOps-Project\\Tools\\Trivy\\trivy.exe" (
                        echo Trivy executable found
                        "C:\\AWS-DevOps-Project\\Tools\\Trivy\\trivy.exe" --version
                    ) else (
                        echo ERROR: Trivy executable not found
                        exit /b 1
                    )
                '''
            }
        }

        stage('Docker Build') {
            steps {
                bat "docker build -t wealth-management-app:${params.APP_VERSION} -f docker\\Dockerfile ."
            }
        }

        stage('Trivy Vulnerability Scan') {
            steps {
                bat """
                    if not exist reports mkdir reports

                    echo Generating Trivy vulnerability report...

                    "C:\\AWS-DevOps-Project\\Tools\\Trivy\\trivy.exe" image --scanners vuln --severity HIGH,CRITICAL --format json --output reports\\trivy-image-report.json wealth-management-app:${params.APP_VERSION}

                    echo Generating Trivy package inventory report...

                    "C:\\AWS-DevOps-Project\\Tools\\Trivy\\trivy.exe" image --scanners vuln --list-all-pkgs --format json --output reports\\trivy-packages.json wealth-management-app:${params.APP_VERSION}
                """

                echo 'Trivy vulnerability report generated.'
                echo 'Trivy package inventory report generated.'
            }
        }

        stage('Trivy Security Quality Gate') {
            steps {
                echo 'Checking Docker image for CRITICAL vulnerabilities...'

                bat """
                    "C:\\AWS-DevOps-Project\\Tools\\Trivy\\trivy.exe" image --scanners vuln --severity CRITICAL --exit-code 1 --format table wealth-management-app:${params.APP_VERSION}
                """

                echo 'Security Quality Gate PASSED. No CRITICAL vulnerabilities found.'
            }
        }

        stage('Deploy DEV') {
            when {
                expression {
                    params.ENVIRONMENT == 'DEV'
                }
            }
            steps {
                echo 'DEV environment selected'

                bat "docker rm -f ${env.DOCKER_CONTAINER} 2>NUL || exit /b 0"

                bat "docker run -d --name ${env.DOCKER_CONTAINER} -p 5001:5000 wealth-management-app:${params.APP_VERSION}"
            }
        }

        stage('Deploy QA') {
            when {
                expression {
                    params.ENVIRONMENT == 'QA'
                }
            }
            steps {
                echo 'QA environment selected'

                bat "docker rm -f ${env.DOCKER_CONTAINER} 2>NUL || exit /b 0"

                bat "docker run -d --name ${env.DOCKER_CONTAINER} -p 5001:5000 wealth-management-app:${params.APP_VERSION}"
            }
        }

        stage('Production Approval') {
            when {
                expression {
                    params.ENVIRONMENT == 'PRODUCTION'
                }
            }
            steps {
                input(
                    message: 'Do you approve the Production deployment?',
                    ok: 'Approve Deployment'
                )

                echo 'Production deployment approved by user'
            }
        }

        stage('Deploy PRODUCTION') {
            when {
                expression {
                    params.ENVIRONMENT == 'PRODUCTION'
                }
            }
            steps {
                echo 'PRODUCTION environment selected'
                echo 'Production deployment is not configured in this local practice.'
            }
        }
    }

    post {
        always {
            echo 'Jenkins Pipeline Execution Completed'

            junit testResults: 'reports/pytest-results.xml', allowEmptyResults: true

            archiveArtifacts(
                artifacts: 'reports/*.xml,reports/*.json',
                allowEmptyArchive: true,
                fingerprint: true
            )

            deleteDir()
        }

        success {
            echo 'SUCCESS: Wealth Management Application Pipeline Completed Successfully'

            emailext(
                to: 'dipika2000marathe@gmail.com',
                subject: "SUCCESS: ${env.JOB_NAME} - Build #${env.BUILD_NUMBER}",
                body: """
Hello,

Your Jenkins Pipeline completed successfully.

Project: ${env.JOB_NAME}
Build Number: ${env.BUILD_NUMBER}
Status: SUCCESS

Check Console Output:
${env.BUILD_URL}

Regards,
Jenkins
"""
            )
        }

        failure {
            echo 'FAILURE: Jenkins Pipeline Failed'

            emailext(
                to: 'dipika2000marathe@gmail.com',
                subject: "FAILURE: ${env.JOB_NAME} - Build #${env.BUILD_NUMBER}",
                body: """
Hello,

Your Jenkins Pipeline has failed.

Project: ${env.JOB_NAME}
Build Number: ${env.BUILD_NUMBER}
Status: FAILURE

Check Console Output:
${env.BUILD_URL}

Regards,
Jenkins
"""
            )
        }

        aborted {
            echo 'ABORTED: Jenkins Pipeline was cancelled.'
        }

        unstable {
            echo 'UNSTABLE: Jenkins Pipeline completed with warnings.'

            emailext(
                to: 'dipika2000marathe@gmail.com',
                subject: "UNSTABLE: ${env.JOB_NAME} - Build #${env.BUILD_NUMBER}",
                body: """
Hello,

Your Jenkins Pipeline completed with warnings.

Project: ${env.JOB_NAME}
Build Number: ${env.BUILD_NUMBER}
Status: UNSTABLE

Check Console Output:
${env.BUILD_URL}

Regards,
Jenkins
"""
            )
        }
    }
}
