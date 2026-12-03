# CloudStatus – Flask Application with Docker

## 1. Project Overview

CloudStatus is a simple web-based infrastructure monitoring dashboard developed using Python Flask and Docker.

The application displays simulated server metrics such as CPU usage, memory usage, disk usage, and application uptime.

This project demonstrates basic Docker containerization and deployment of a Python Flask application.

## 2. Technologies Used

- Python 3.12
- Flask 3.1.3
- Gunicorn 23.0.0
- Docker
- HTML5
- CSS3
- Git and GitHub

## 3. Project Features

- Simple infrastructure monitoring dashboard
- Server health status
- CPU usage display
- Memory usage display
- Disk usage display
- Application uptime
- Health check API
- Server status JSON API
- Docker container deployment

Note: Server metrics are simulated demo values and are not collected from actual infrastructure.

## 4. Project Structure

```text
cloudstatus-docker-project/
├── app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── README.md
├── LICENSE
├── templates/
│   └── index.html
├── static/
│   └── style.css
└── screenshots/
```

## 5. Dockerfile

```dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000

ENV PORT=5000

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "2", "--access-logfile", "-", "app:app"]
```

## 6. Installation and Deployment

### Step 1: Clone Repository

```bash
git clone https://github.com/sagarzinjad1106/cloudstatus-docker-project
cd cloudstatus-docker-project
```

### Step 2: Build Docker Image

```bash
docker build -t cloudstatus-app:1.1 .
```

### Step 3: Run Docker Container

```bash
docker run -d --name cloudstatus-container -p 5000:5000 cloudstatus-app:1.1
```

### Step 4: Verify Container

```bash
docker ps
```

### Step 5: View Container Logs

```bash
docker logs cloudstatus-container
```

## 7. Application Testing

Open the following URLs in a browser:

- Dashboard: http://localhost:5000
- Health API: http://localhost:5000/health
- Server Status API: http://localhost:5000/api/status

Expected health response:

```json
{
  "status": "healthy",
  "application": "CloudStatus",
  "message": "Application is running successfully"
}
```

## 8. Docker Commands Used

| Command | Purpose |
|---|---|
| docker --version | Check Docker version |
| docker images | List Docker images |
| docker build | Build Docker image |
| docker run | Run a container |
| docker ps | List running containers |
| docker ps -a | List all containers |
| docker logs | View container logs |
| docker stop | Stop a container |
| docker rm | Remove a container |

## 9. Problems Faced and Solutions

### Problem 1: Flask Development Server Warning

**Issue:** Flask displayed a warning that its development server should not be used for production deployment.

**Solution:** Updated the application startup command to use Gunicorn as the WSGI server.

### Problem 2: Docker Container Port Access

**Issue:** The application needs to be accessible outside the container.

**Solution:** Configured Docker port mapping using `-p 5000:5000` and Flask/Gunicorn binding to `0.0.0.0`.

## 10. Learning Outcomes

- Understanding Docker images and containers
- Writing a Dockerfile
- Building and running Docker images
- Container port mapping
- Deploying a Flask application using Docker
- Viewing and troubleshooting container logs
- Using Git and GitHub for version control

## 11. Original Open Source Repository

This project was developed by forking the following open-source Flask repository:

https://github.com/mmumshad/simple-webapp-flask

The original repository and its license are retained for attribution.

## 12. Author

Sagar Zinjad

Cloud Intern Assignment – Flask Application Deployment using Docker
