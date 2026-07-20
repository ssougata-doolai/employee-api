# docs/10-aws-ec2.md

# AWS EC2

---

# Introduction

After building and publishing our Docker image, we need a server capable of running it.

Amazon EC2 (Elastic Compute Cloud) provides virtual machines in the cloud.

Instead of running the application on our laptop, we deploy it to an EC2 instance where it becomes accessible over the Internet.

---

# What is EC2?

EC2 is Amazon's virtual server service.

Think of it as renting a Linux computer from AWS.

```
Your Laptop

↓

Windows

↓

Runs Application
```

becomes

```
AWS Data Center

↓

Ubuntu Server

↓

Runs Application
```

---

# Why EC2?

Applications running on personal computers are

- Not always online
- Limited by local hardware
- Difficult to access remotely

Cloud servers solve these problems.

Advantages

- 24/7 availability
- Public Internet access
- Scalable
- Reliable

---

# EC2 Architecture

```
Internet

↓

Public IP

↓

Security Group

↓

EC2 Instance

↓

Ubuntu

↓

Docker

↓

FastAPI
```

---

# AMI (Amazon Machine Image)

An AMI is the operating system template used to create an EC2 instance.

Examples

- Ubuntu
- Amazon Linux
- Debian
- Windows Server

Our project uses

```
Ubuntu Server 24.04 LTS
```

---

# Instance Types

AWS offers many virtual machine sizes.

Examples

```
t2.micro

t3.micro

m5.large

c7g.large
```

For this learning project,

```
t2.micro
```

or

```
t3.micro
```

is sufficient.

---

# Key Pair

Unlike traditional servers,

password login is disabled.

AWS generates

```
employee-api-key.pem
```

This file proves your identity.

Connection

```
Laptop

↓

SSH Key

↓

EC2
```

---

# Security Groups

Security Groups act as virtual firewalls.

Rules define

```
Allow

↓

SSH

22
```

```
HTTP

80
```

```
HTTPS

443
```

Only allowed traffic reaches the server.

---

# Public IP

Each EC2 instance receives a public IP.

Example

```
54.xx.xx.xx
```

This IP becomes the public address of the application.

---

# Connecting Using SSH

Example

```bash
ssh -i employee-api-key.pem ubuntu@54.xxx.xxx.xxx
```

Explanation

```
ssh

↓

Private Key

↓

Username

↓

Public IP
```

---

# Updating Ubuntu

Before installing software

```bash
sudo apt update

sudo apt upgrade -y
```

Keeping the server updated improves stability and security.

---

# Installing Docker

```bash
sudo apt install docker.io -y
```

Enable Docker

```bash
sudo systemctl enable docker
```

Start Docker

```bash
sudo systemctl start docker
```

---

# Running Docker Without sudo

```bash
sudo usermod -aG docker ubuntu
```

Then

```bash
newgrp docker
```

Now Docker commands work without root privileges.

---

# Installing Docker Compose

Modern Docker versions include

```
docker compose
```

If required

```bash
sudo apt install docker-compose-plugin
```

---

# Verifying Installation

```bash
docker version

docker compose version
```

---

# Logging Into GHCR

Before downloading private images

```bash
docker login ghcr.io
```

Authentication is required.

---

# Pulling the Image

```bash
docker pull ghcr.io/<username>/employee-api:latest
```

Now the application exists on the server.

---

# Running the Container

```bash
docker run -d \
-p 80:8000 \
ghcr.io/<username>/employee-api:latest
```

Meaning

```
Internet

↓

Port 80

↓

Container

↓

Port 8000
```

---

# Verifying Deployment

Open

```
http://<public-ip>/health
```

Expected response

```json
{
  "status":"healthy"
}
```

The application is now publicly accessible.

---

# Deployment Architecture

```
GitHub

↓

GitHub Actions

↓

GHCR

↓

AWS EC2

↓

Docker

↓

FastAPI
```

---

# Best Practices

- Use SSH keys.
- Restrict Security Group rules.
- Keep Ubuntu updated.
- Remove unused Docker images.
- Monitor server resources.
- Never expose unnecessary ports.

---

# Common Mistakes

- Forgetting to open port 80
- Losing the PEM key
- Using root user
- Forgetting Docker permissions
- Blocking SSH

---

# Future Improvements

As the project evolves we will replace the manual deployment with an automated deployment pipeline.

Future additions include

- GitHub Actions Deployment
- Nginx Reverse Proxy
- HTTPS
- Domain Name
- Auto Restart
- Monitoring
- Logging

---

# Summary

Amazon EC2 provides a cloud-hosted Linux server capable of running Docker containers. It serves as the deployment target for our CI/CD pipeline and transforms the application from a locally running project into a publicly accessible cloud service.