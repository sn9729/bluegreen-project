pipeline {
    agent any

    environment {
        IMAGE_TAG = "${BUILD_NUMBER}"
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build Docker Image') {
            steps {
                bat "docker build -f Dockerfile.flask -t bluegreen-app:%IMAGE_TAG% ."
            }
        }

        stage('Deploy Green') {
            steps {
                bat """
set KUBECONFIG=C:\\Users\\mailt\\.kube\\config
kubectl set image deployment/green-app green-container=bluegreen-app:%IMAGE_TAG%
kubectl rollout restart deployment green-app
"""
            }
        }
    }
}