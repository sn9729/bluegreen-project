pipeline {
    agent any

    stages {

        stage('Checkout Code') {
            steps {
                checkout scm
            }
        }

        stage('Build Docker Image') {
            steps {
                bat 'docker build -f Dockerfile.flask -t bluegreen-app:v2 .'
            }
        }

        stage('Deploy Green') {
            steps {
                bat '''
set KUBECONFIG=C:\\Users\\mailt\\.kube\\config
kubectl apply -f green-deployment.yaml --validate=false
kubectl rollout restart deployment green-app
'''
            }
        }
    }

    post {
        success {
            echo 'Deployment Successful'
        }
        failure {
            echo 'Deployment Failed'
        }
    }
}