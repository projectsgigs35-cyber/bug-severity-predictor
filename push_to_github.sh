#!/bin/bash

# GitHub Push Script for Bug Severity Predictor
# Run this after creating your GitHub repository

echo "🚀 Pushing Bug Severity Predictor to GitHub..."

# Check if remote origin is set
if git remote get-url origin > /dev/null 2>&1; then
    echo "✅ Remote origin already configured"
else
    echo "❌ No remote origin found!"
    echo ""
    echo "📋 To set up your GitHub repository:"
    echo "1. Go to https://github.com and sign in"
    echo "2. Click 'New repository'"
    echo "3. Name it: 'bug-severity-predictor' or your preferred name"
    echo "4. Don't initialize with README, .gitignore, or license"
    echo "5. Click 'Create repository'"
    echo "6. Copy the repository URL"
    echo ""
    read -p "Enter your GitHub repository URL: " repo_url
    if [ -z "$repo_url" ]; then
        echo "❌ No URL provided. Exiting..."
        exit 1
    fi
    git remote add origin "$repo_url"
    echo "✅ Remote origin added: $repo_url"
fi

# Push to GitHub
echo "📤 Pushing code to GitHub..."
git push -u origin main

if [ $? -eq 0 ]; then
    echo ""
    echo "🎉 Success! Your Bug Severity Predictor is now on GitHub!"
    echo ""
    echo "🌐 Your repository URL:"
    git remote get-url origin
    echo ""
    echo "📋 Next steps:"
    echo "1. Go to your GitHub repository"
    echo "2. Click 'Settings' → 'Pages'"
    echo "3. Set source to 'Deploy from a branch'"
    echo "4. Select 'main' branch and '/docs' folder"
    echo "5. Click 'Save' - your site will be live at:"
    echo "   https://YOUR_USERNAME.github.io/REPOSITORY_NAME/"
    echo ""
    echo "🚀 For Streamlit Cloud deployment:"
    echo "1. Go to https://share.streamlit.io"
    echo "2. Connect your GitHub repository"
    echo "3. Set main file path to: app.py"
    echo "4. Click Deploy!"
else
    echo "❌ Push failed. Please check your repository URL and try again."
    exit 1
fi