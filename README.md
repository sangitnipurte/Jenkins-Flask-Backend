# Jenkins Flask Backend

Flask REST API developed for the Jenkins CI/CD Pipeline Assignment.

## Technologies
- Python
- Flask
- Flask-CORS
- Gunicorn
- AWS EC2
- Jenkins
- GitHub
- PM2

## API Endpoints
- GET /
- GET /api/health
- GET /api/message

## Local Setup

python -m venv venv

Windows:
venv\Scripts\activate

Linux:
source venv/bin/activate

pip install -r requirements.txt

python app.py

## Deployment
The Flask backend will be deployed on AWS EC2 using Jenkins CI/CD.

Application Port: 5000

## CI/CD Pipeline
Jenkins will automatically:
1. Pull the latest source code from GitHub.
2. Install Python dependencies.
3. Run validation tests.
4. Deploy the updated application.
5. Restart the Flask service using PM2.
