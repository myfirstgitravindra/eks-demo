pipeline {
    agent any
    triggers { githubPush() }

    stages {
        stage('Clone') {
            steps {
                checkout scm
            }
        }
        stage('Build') {
            steps {
                sh 'docker build -t 603401240749.dkr.ecr.us-east-1.amazonaws.com/eks-demo:$BUILD_NUMBER .'
            }
        }
        stage('Push') {
            steps {
                sh 'aws ecr get-login-password --region us-east-1 | docker login -u AWS --password-stdin 603401240749.dkr.ecr.us-east-1.amazonaws.com'
                sh 'docker push 603401240749.dkr.ecr.us-east-1.amazonaws.com/eks-demo:$BUILD_NUMBER'
            }
        }
        stage('Deploy') {
            steps {
                sh 'aws eks update-kubeconfig --region us-east-1 --name demo-eks'
                sh 'kubectl create namespace demo --dry-run=client -o yaml | kubectl apply -f -'
                sh 'sed "s|image:.*|image: 603401240749.dkr.ecr.us-east-1.amazonaws.com/eks-demo:$BUILD_NUMBER|" k8s/deployment.yaml | kubectl apply -f -'
                sh 'kubectl apply -f k8s/service.yaml'
                sh 'kubectl rollout status deployment/eks-demo -n demo --timeout=180s'
                sh 'kubectl get pods,svc -n demo'
            }
        }
    }
}
