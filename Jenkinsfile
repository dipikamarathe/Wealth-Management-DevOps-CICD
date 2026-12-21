
pipeline {
    agent any

    stages {
        stage('Build') {
            steps {
                echo 'Building Wealth Management Application'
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
                bat 'docker build -t wealth-management-app:jenkins-1 -f docker\\Dockerfile .'
            }
        }

        stage('Deploy') {
            steps {
                bat 'docker rm -f wealth-auto-deploy 2>NUL || exit /b 0'
                bat 'docker run -d --name wealth-auto-deploy -p 5001:5000 wealth-management-app:jenkins-1'
            }
        }
	        stage('Failure Test') {
            steps {
                bat 'exit /b 1'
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
