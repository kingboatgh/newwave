#!/bin/bash

# NewWave GitHub Setup Script
# This script helps set up and push the project to GitHub

# Check if GitHub username is provided
if [ -z "$1" ]; then
    echo "Usage: bash setup_github.sh YOUR_GITHUB_USERNAME"
    echo "Example: bash setup_github.sh kingsleyboateng"
    exit 1
fi

GITHUB_USERNAME=$1
REPO_NAME="newwave"

# Initialize git repository
echo "Initializing git repository..."
git init

# Add all files
echo "Adding files to git..."
git add .

# Make first commit
echo "Making first commit..."
git commit -m "Initial commit: NewWave movie streaming app with TMDB and streaming server integration"

# Create repository on GitHub
echo "Creating repository on GitHub..."
curl -s -H "Authorization: token $GITHUB_TOKEN" \
    -d "{\"name\":\"$REPO_NAME\",\"description\":\"Modern movie and streaming app\",\"private\":false,\"auto_init\":false}" \
    "https://api.github.com/user/repos"

# Add remote
echo "Adding remote origin..."
git remote add origin https://github.com/$GITHUB_USERNAME/$REPO_NAME.git

# Push to GitHub
echo "Pushing to GitHub..."
git branch -M main
git push -u origin main

echo ""
echo "✅ Successfully pushed to GitHub!"
echo "Repository URL: https://github.com/$GITHUB_USERNAME/$REPO_NAME"
echo ""
echo "Next steps:"
echo "1. Go to https://github.com/$GITHUB_USERNAME/$REPO_NAME"
echo "2. Set up GitHub Pages (optional)"
echo "3. Add a README.md if you want more details"
