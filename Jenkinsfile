
pipeline {
    agent any

    environment {
        IMAGE_NAME = 'hafsaaye/cicd-build-predictor'
    }

    stages {
        stage('Build Docker Image') {
            steps {
                sh 'docker build -t $IMAGE_NAME:latest .'
            }
        }

        stage('Push Image to Docker Hub') {
            steps {
                withCredentials([
                    usernamePassword(
                        credentialsId: 'dockerhub-credentials',
                        usernameVariable: 'DOCKER_USER',
                        passwordVariable: 'DOCKER_PASS'
                    )
                ]) {
                    sh '''
                        echo "$DOCKER_PASS" | docker login \
                            -u "$DOCKER_USER" --password-stdin
                        docker push $IMAGE_NAME:latest
                        docker logout
                    '''
                }
            }
        }

        stage('Run Prediction Application') {
            steps {
                sh '''
                    mkdir -p test/output
                    docker compose run --rm --no-build predictor
                '''
            }
        }
    }

    post {
        success {
            archiveArtifacts artifacts: 'test/output/predictions.csv',
                             allowEmptyArchive: true
            echo 'Pipeline completed successfully.'
        }

        failure {
            echo 'Pipeline failed. Check the Console Output.'
        }
    }
}
