# GitHub Setup Guide for NewWave

Follow these steps to push your NewWave project to GitHub.

## Method 1: Using GitHub Desktop (Easiest)

### Step 1: Install GitHub Desktop
Download and install from: https://desktop.github.com/

### Step 2: Create a New Repository
1. Open GitHub Desktop
2. Click "File" > "Add Local Repository"
3. Select the `newwave` folder
4. Click "Create Repository"

### Step 3: Publish to GitHub
1. Click "Publish repository" button
2. Enter a name (e.g., "newwave")
3. Choose public or private
4. Click "Publish repository"

### Step 4: Add .env to Git Ignore
1. In GitHub Desktop, go to "Repository" > "Repository Settings"
2. Add `.env` to the gitignore
3. Commit the changes

## Method 2: Using Command Line

### Step 1: Initialize Git Repository
```bash
cd /Users/kingsleyboateng/Desktop/fireworks/newwave
 git init
```

### Step 2: Add Files and Commit
```bash
 git add .
 git commit -m "Initial commit: NewWave movie streaming app"
```

### Step 3: Create Repository on GitHub
1. Go to https://github.com/new
2. Enter repository name: `newwave`
3. Choose public or private
4. **DO NOT** initialize with README, .gitignore, or license
5. Click "Create repository"

### Step 4: Add Remote and Push
```bash
 git branch -M main
 git remote add origin https://github.com/YOUR_USERNAME/newwave.git
 git push -u origin main
```

Replace `YOUR_USERNAME` with your actual GitHub username.

## Method 3: Using This Script

### Step 1: Make script executable
```bash
chmod +x setup_github.sh
```

### Step 2: Run the script
```bash
./setup_github.sh YOUR_GITHUB_USERNAME
```

Note: This requires a GitHub personal access token with repo permissions.

## Important Notes

### .env File
The `.env` file contains your TMDB API key. **DO NOT** commit this to GitHub!

The `.gitignore` file already excludes `.env`, but double-check:
```bash
git status
```

If `.env` appears, remove it:
```bash
 git rm --cached .env
```

### First Time Git Setup
If you haven't set up git before:
```bash
 git config --global user.name "Your Name"
 git config --global user.email "your.email@example.com"
```

## After Pushing to GitHub

### 1. Set Up GitHub Repository
- Add a description
- Add topics (e.g., flask, python, streaming, movies)
- Add a license (MIT recommended)

### 2. Enable GitHub Pages (Optional)
If you want to host a demo:
1. Go to Settings > Pages
2. Select "main" branch
3. Save

### 3. Add README Badges
Edit your README.md to include:
- Build status
- License
- Python version
- etc.

## Troubleshooting

### Authentication Failed
If you get authentication errors:

1. **Create a Personal Access Token:**
   - Go to GitHub > Settings > Developer Settings > Personal Access Tokens
   - Generate a new token with `repo` permissions
   - Copy the token

2. **Use the token in the URL:**
   ```bash
   git remote set-url origin https://YOUR_USERNAME:YOUR_TOKEN@github.com/YOUR_USERNAME/newwave.git
   ```

### Repository Already Exists
If you get "repository already exists":
```bash
 git remote remove origin
 git remote add origin https://github.com/YOUR_USERNAME/newwave.git
```

### Large Files
If you have large files that GitHub rejects:
1. Install git-lfs: https://git-lfs.com/
2. Track large files: `git lfs track "*.psd"`

## Next Steps

Once your project is on GitHub:

1. ✅ Share the repository link with friends
2. ✅ Add a README.md with screenshots
3. ✅ Set up CI/CD (GitHub Actions)
4. ✅ Add issues and project boards
5. ✅ Create releases for major versions

## Need Help?

If you encounter any issues:
1. Check GitHub's documentation: https://docs.github.com/
2. Google the error message
3. Ask in GitHub Community: https://github.community/

---

**Happy coding!** 🚀
