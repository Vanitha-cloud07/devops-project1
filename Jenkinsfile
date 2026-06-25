pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Checking out code...'
            }
        }

        stage('Build Docker Image') {
            steps {
                echo 'Building Docker image...'
                sh 'docker build -t python-app .'
            }
        }

        stage('Deploy to Kubernetes') {
            steps {
                echo 'Deploying to EKS...'
                sh 'kubectl apply -f kubernetes/deployment.yml'
                sh 'kubectl apply -f kubernetes/service.yml'
            }
        }
    }
}