#!/bin/bash

echo "🔹 Updating system packages..."
sudo apt update && sudo apt upgrade -y

echo "🔹 Installing essential build tools..."
sudo apt install -y build-essential git curl wget

echo "🔹 Installing Python + pip + venv..."
sudo apt install -y python3 python3-pip python3-venv

# ==== GitHub Config ====
GITHUB_USER="Divyansh-9"
GITHUB_EMAIL="divyanshuniyal185@gmail.com"
GITHUB_REPO="https://github.com/$GITHUB_USER/sandbox-project.git"
PROJECT_NAME="sandbox_project"

echo "🔹 Configuring Git..."
git config --global user.name "$GITHUB_USER"
git config --global user.email "$GITHUB_EMAIL"

echo "🔹 Setting up project directory..."
mkdir -p ~/$PROJECT_NAME
cd ~/$PROJECT_NAME

# If repo exists, clone it, else init new git repo
if git ls-remote $GITHUB_REPO &>/dev/null; then
    echo "🔹 Cloning GitHub repo..."
    git clone $GITHUB_REPO .
else
    echo "🔹 No GitHub repo found, initializing new repo..."
    git init
    git branch -m main
fi

echo "🔹 Creating Python virtual environment..."
python3 -m venv venv
source venv/bin/activate

echo "🔹 Upgrading pip..."
pip install --upgrade pip

echo "🔹 Installing required Python libraries..."
pip install psutil flask matplotlib

echo "🔹 Creating project folder structure..."
mkdir -p src tests docs scripts

# Add placeholder files
echo "# Sandbox Project" > README.md
echo "__pycache__/" > .gitignore
touch src/__init__.py
touch tests/__init__.py

# First commit if repo newly created
if [ -z "$(git log --oneline 2>/dev/null)" ]; then
    git add .
    git commit -m "Initial project setup with structure"
    git remote add origin $GITHUB_REPO 2>/dev/null || true
fi

echo "✅ Setup complete!"
echo "👉 To start working each time, run:"
echo "   cd ~/$PROJECT_NAME"
echo "   source venv/bin/activate"
