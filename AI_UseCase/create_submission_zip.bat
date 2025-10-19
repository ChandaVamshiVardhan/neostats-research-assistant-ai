@echo off
REM NeoStats AI Challenge - Submission ZIP Creator (Windows)
REM This script creates a clean ZIP file for submission without virtual environments

echo ========================================
echo NeoStats AI Challenge - Creating Submission ZIP
echo ========================================
echo.

SET PROJECT_DIR=AI_UseCase
SET OUTPUT_NAME=NeoStats_Research_Assistant_AI_Submission.zip

REM Check if PowerShell is available
where powershell >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo Error: PowerShell is required but not found!
    pause
    exit /b 1
)

echo Creating submission package...
echo.

REM Use PowerShell to create ZIP file
powershell -Command "& { $exclude = @('*venv*', '*env*', '*__pycache__*', '*.pyc', '*secrets.toml', '*.git*', '*.DS_Store', '*.log'); Get-ChildItem -Path '%PROJECT_DIR%' -Recurse | Where-Object { $excluded = $false; foreach($pattern in $exclude) { if($_.FullName -like $pattern) { $excluded = $true; break } }; -not $excluded } | Compress-Archive -DestinationPath '%OUTPUT_NAME%' -Force }"

if exist "%OUTPUT_NAME%" (
    for %%A in ("%OUTPUT_NAME%") do set FILE_SIZE=%%~zA
    echo.
    echo ========================================
    echo Success! Submission ZIP created:
    echo    File: %OUTPUT_NAME%
    echo    Size: %FILE_SIZE% bytes
    echo.
    echo What's included:
    echo    - All source code
    echo    - Configuration files
    echo    - Documentation
    echo    - Requirements.txt
    echo.
    echo What's excluded:
    echo    - Virtual environments
    echo    - Cache files
    echo    - Secrets
    echo    - Git files
    echo.
    echo Ready to submit!
    echo ========================================
) else (
    echo Error: Failed to create ZIP file
    pause
    exit /b 1
)

echo.
echo Press any key to exit...
pause >nul

