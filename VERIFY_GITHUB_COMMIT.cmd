@echo off
setlocal
cd /d "%~dp0"
echo RetroBooth v0.9.10 Hotfix 2 - Verify actual Git Commit BEFORE Push
 echo This tool only reads Git history. It does NOT edit, commit, or push files.
 echo FIRST: use GitHub Desktop to Commit ALL changes to main (including two JSON manifests).
set /p REPO=Paste your existing retro_guestbook clone folder path: 
set "REPO=%REPO:"=%"
if "%REPO%"=="" (echo No path. & pause & exit /b 1)
where node >nul 2>&1
if errorlevel 1 (echo Node.js 22 or newer is required. & pause & exit /b 1)
node "%~dp0tools\check-release-integrity.mjs" "--root=%REPO%" --require-git --require-head
if errorlevel 1 (
 echo.
 echo STOP: do NOT Push or Build yet. GitHub Desktop likely did not include every canonical file in the commit.
 echo Make sure RELEASE_SOURCE_SHA256.json AND MANIFEST_SHA256.json are COMMITTED in main.
 pause
 exit /b 1
)
echo.
echo PASS: Current main branch HEAD includes the full verified release.
echo You may now click Push origin in GitHub Desktop. After Push, run Source Preflight Fast.
pause
