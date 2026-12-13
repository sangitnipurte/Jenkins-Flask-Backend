
pipeline {
    agent any

    options {
        timestamps()
        disableConcurrentBuilds()
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    python3 -m venv .venv
                    .venv/bin/python -m pip install -r requirements.txt
                '''
            }
        }

        stage('Test Flask') {
            steps {
                sh '''
                    .venv/bin/python -m compileall -q app.py
                    .venv/bin/python -c "from app import app; c=app.test_client(); r=c.get('/api/health'); assert r.status_code == 200; assert r.json['status'] == 'healthy'"
                '''
            }
        }

        stage('Deploy Flask') {
            steps {
                sh '''
                    sudo -n -u ubuntu /usr/local/bin/deploy-flask-cicd
                '''
            }
        }

        stage('Verify Deployment') {
            steps {
                sh '''
                    curl --fail --retry 5 --retry-delay 2 \
                      http://127.0.0.1:5000/api/health
                '''
            }
        }
    }

    post {
        success {
            echo 'Flask CI/CD pipeline completed successfully!'
        }
        failure {
            echo 'Flask CI/CD pipeline failed.'
        }
    }
}
