# 🚀 Automated CI/CD Web App Pipeline (Docker + GitHub Actions + AWS EC2)

An end-to-end Continuous Integration and Continuous Deployment (CI/CD) pipeline that automatically builds, containerizes, and deploys a Python Flask web application to an AWS EC2 Ubuntu server on every push to `main`.

## 🏗️ Architecture Flow
1. **Code Push:** Developer pushes changes to the `main` branch on GitHub.
2. **CI Stage (GitHub Actions):** Builds a lightweight Python `slim` Docker image using Gunicorn and pushes it to Docker Hub.
3. **CD Stage (SSH Deployment):** Connects securely to an AWS EC2 instance, pulls the updated image, replaces the running container with zero manual intervention, and cleans up dangling images.

## 🛠️ Tech Stack
- **Application:** Python, Flask, Gunicorn
- **Containerization:** Docker
- **CI/CD:** GitHub Actions
- **Cloud Infrastructure:** AWS EC2 (Ubuntu 22.04), Security Groups (Ports 22, 80)

## ⚙️ Setup & Configuration

1. **Provision an AWS EC2 Instance:** Launch an Ubuntu or Amazon Linux instance, install Docker, and open inbound traffic on ports `22` (SSH) and `80` (HTTP).
2. **Configure Repository Secrets:** Navigate to **Settings → Secrets and variables → Actions** and add the following encrypted variables:
   - `DOCKER_USERNAME` — Docker Hub account username
   - `DOCKER_PASSWORD` — Docker Hub personal access token
   - `EC2_HOST` — Public IPv4 address of the target EC2 instance
   - `EC2_SSH_KEY` — Private `.pem` key paired with the EC2 instance
3. **Trigger Deployment:** Push any commit to the `main` branch to automatically build the image and update the running container.


## 🐛 Key Troubleshooting & Lessons Learned
- **Port Binding:** Mapped host port `80` to container port `5000` (`-p 80:5000`) so users can access the app via the EC2 Public IP without specifying a port.
- **Disk Space Management:** Added `docker image prune -f` in the deployment script to prevent old Docker layers from filling up the 8 GB EBS root volume on `t2.micro`/`t3.micro`.
