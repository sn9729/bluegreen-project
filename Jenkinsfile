pipeline {
    agent any

    environment {
        TAG = "${BUILD_NUMBER}"
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build Image') {
            steps {
                bat "docker build -f Dockerfile.flask -t bluegreen-app:%TAG% ."
            }
        }

        stage('Deploy Green') {
            steps {
                bat """
set KUBECONFIG=C:\\Users\\mailt\\.kube\\config
kubectl set image deployment/green-app bluegreen-container=bluegreen-app:%TAG%
kubectl rollout restart deployment green-app
"""
            }
        }
    }
}