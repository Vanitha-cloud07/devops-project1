pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Code checked out from GitHub'
            }
        }

        stage('Verify Project Files') {
            steps {
                sh 'ls -R'
            }
        }

        stage('CI Complete') {
            steps {
                echo 'CI pipeline completed successfully'
            }
        }
    }
}