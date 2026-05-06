# my-task-manager

# =========================
# 🛠️ Tech Stack
# =========================

# Backend
# - Python 3.11
# - Flask

# Frontend
# - HTML5
# - CSS3
# - Jinja2 Templates

# DevOps Tools
# - Docker
# - Kubernetes (K8s)



# =========================
# ✨ Features
# =========================

# - Interactive UI for adding tasks
# - Multiple priority levels:
#     High
#     Medium
#     Low
# - Color-coded task display
# - Docker container support
# - Kubernetes Deployment and Service support
# - Scalable architecture with multiple replicas



# =========================
# 🚀 How to Run
# =========================


# ---------------------------------
# 1. Run Locally
# ---------------------------------

# Install required dependencies
pip install -r requirements.txt

# Run Flask application
python app.py

# Open in browser
# http://localhost:5000



# ---------------------------------
# 2. Run Using Docker
# ---------------------------------

# Build Docker image
docker build -t task-manager-app .

# Run Docker container
docker run -d -p 5000:5000 task-manager-app



# ---------------------------------
# 3. Run Using Kubernetes
# ---------------------------------

# Apply Deployment
kubectl apply -f deployment.yaml

# Apply Service
kubectl apply -f service.yaml

# Check running pods
kubectl get pods

# Check services
kubectl get services