pipeline {
    agent any

    stages {

        stage('Build Green Image') {
            steps {
                bat 'docker build -f Dockerfile.flask -t bluegreen-app:v2 .'
            }
        }

        stage('Load Image to Minikube') {
            steps {
                bat 'minikube image load bluegreen-app:v2'
            }
        }

        stage('Deploy Green') {
            steps {
                bat 'kubectl apply -f green-deployment.yaml'
            }
        }

        stage('Switch Traffic') {
            steps {
                bat 'kubectl patch service bluegreen-service --type merge -p "{\\"spec\\":{\\"selector\\":{\\"app\\":\\"bluegreen\\",\\"version\\":\\"green\\"}}}"'
            }
        }
    }
}