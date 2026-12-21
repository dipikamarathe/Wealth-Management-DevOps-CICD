pipeline {
    agent any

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
                echo "Building Wealth Management Application"
                echo "Build Number: ${env.BUILD_NUMBER}"
                echo "Job Name: ${env.JOB_NAME}"
                echo "Application Name: ${env.APP_NAME}"
                echo "Container Name: ${env.DOCKER_CONTAINER}"
                echo "Selected Environment: ${params.ENVIRONMENT}"
                echo "Application Version: ${params.APP_VERSION}"
            }
        }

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
                bat 'py -m pytest tests\\test_app.py -v'
            }
        }

        stage('Docker Check') {
            steps {
                bat 'docker version'
            }
        }

        stage('Docker Build') {
            steps {
                bat "docker build -t wealth-management-app:${params.APP_VERSION} -f docker\\Dockerfile ."
            }
        }

        stage('Deploy') {
            steps {
                echo "Deploying to ${params.ENVIRONMENT}"

                bat "docker rm -f ${env.DOCKER_CONTAINER} 2>NUL || exit /b 0"

                bat "docker run -d --name ${env.DOCKER_CONTAINER} -p 5001:5000 wealth-management-app:${params.APP_VERSION}"
            }
        }
    }

    post {
        always {
            echo 'Jenkins Pipeline Execution Completed'
        }

        success {
            echo 'SUCCESS: Wealth Management Application Pipeline Completed Successfully'
        }

        failure {
            echo 'FAILURE: Wealth Management Application Pipeline Failed'
        }
    }
}
