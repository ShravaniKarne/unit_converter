pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                git 'https://github.com/ShravaniKarne/unit-converter-pipeline.git'
            }
        }

        stage('Build Docker Image') {
            steps {
                bat 'docker build -t unit-converter-app .'
            }
        }

        stage('Run Container') {
            steps {
                bat '''
                docker stop unit-converter || exit 0
                docker rm unit-converter || exit 0
                docker run -d -p 8003:8003 --name unit-converter unit-converter-app
                '''
            }
        }

        stage('Success') {
            steps {
                echo 'Unit Converter Deployed Successfully'
            }
        }
    }
}
