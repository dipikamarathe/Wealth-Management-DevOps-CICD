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

        stage('Deploy') {
            steps {
                echo 'Deploying Application'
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
    }
}