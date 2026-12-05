
pipeline {
    agent any

    environment {
        IMAGE_NAME = 'hafsaaye/cicd-build-predictor'
    }

    stages {

        stage('Build Docker Image') {
            steps {
                echo 'Building Docker Image...'

                sh '''
                    docker build \
                    -t $IMAGE_NAME:latest .
                '''
            }
        }

        stage('Push Docker Image') {
            steps {
                echo 'Pushing Image to Docker Hub...'

                withCredentials([
                    usernamePassword(
                        credentialsId: 'dockerhub-credentials',
                        usernameVariable: 'DOCKER_USER',
                        passwordVariable: 'DOCKER_PASS'
                    )
                ]) {
                    sh '''
                        echo "$DOCKER_PASS" | \
                        docker login -u "$DOCKER_USER" \
                        --password-stdin

                        docker push $IMAGE_NAME:latest

                        docker logout
                    '''
                }
            }
        }

        stage('Deploy Application') {
            steps {
                echo 'Deploying Application...'

                sh '''
                    export DOCKERHUB_IMAGE=$IMAGE_NAME:latest

                    docker compose pull

                    docker compose run --rm predictor
                '''
            }
        }
    }
}
