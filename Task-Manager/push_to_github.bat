@echo off
echo ========================================
echo   TaskMaster Pro - GitHub Upload
echo ========================================
echo.

echo Step 1: Initializing Git repository...
git init

echo.
echo Step 2: Adding all files...
git add .

echo.
echo Step 3: Creating initial commit...
git commit -m "Initial commit: TaskMaster Pro - Premium Task Manager with Gamification"

echo.
echo Step 4: Adding remote repository...
git remote add origin https://github.com/sami1507/Task-Manager.git

echo.
echo Step 5: Renaming branch to main...
git branch -M main

echo.
echo Step 6: Pushing to GitHub...
echo NOTE: You may be prompted for GitHub credentials
echo Use your Personal Access Token as the password
echo.
git push -u origin main

echo.
echo ========================================
echo   Upload Complete!
echo ========================================
echo.
echo Visit: https://github.com/sami1507/Task-Manager
echo.
pause
