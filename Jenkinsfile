
pipeline {
    agent any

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
                echo "Selected Environment: ${params.ENVIRONMENT}"
                echo "Application Version: ${params.APP_VERSION}"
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
                bat 'docker rm -f wealth-auto-deploy 2>NUL || exit /b 0'
                bat "docker run -d --name wealth-auto-deploy -p 5001:5000 wealth-management-app:${params.APP_VERSION}"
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
