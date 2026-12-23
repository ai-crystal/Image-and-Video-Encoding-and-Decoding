@echo off
chcp 65001 >nul
setlocal
cd /d "%~dp0"

set "KIT=E:\Study\_bookkit"
if not exist "%KIT%\build_all.py" (
    echo [ERROR] _bookkit not found: %KIT%
    pause
    exit /b 1
)

set "PY=python"
set "PYTHONUTF8=1"
where python >nul 2>nul
if errorlevel 1 (
    echo [ERROR] Python not found. Install Python 3.10+ and add it to PATH.
    pause
    exit /b 1
)

"%PY%" -c "import markdown, pygments, pymupdf" >nul 2>nul
if errorlevel 1 (
    echo [setup] Installing Python packages: markdown pygments pymupdf ...
    "%PY%" -m pip install --quiet markdown pygments pymupdf
)

if /i "%~1"=="site" (
    "%PY%" books\build\sitegen.py
    goto done
)

if /i "%~1"=="figures" (
    echo [figures] redrawing all figures ...
    "%PY%" books\build\run_figures.py %2 %3
    goto done
)

if /i "%~1"=="check" (
    "%PY%" books\build\sitegen.py
    "%PY%" books\build\check_all.py
    goto done
)

set "BOOK=%~1"
echo [1/4] Updating site navigation ...
"%PY%" books\build\sitegen.py
if errorlevel 1 (
    echo [ERROR] sitegen failed.
    pause
    exit /b 1
)

echo [2/4] Checking manuscript ...
if "%BOOK%"=="" (
    "%PY%" books\build\check_all.py
) else (
    "%PY%" books\build\check_all.py %BOOK%
)
if errorlevel 1 (
    echo [ERROR] manuscript check failed. Fix the items above first.
    pause
    exit /b 1
)

echo [3/4] Building PDF ...
if "%BOOK%"=="" (
    "%PY%" "%KIT%\build_all.py" --only codec --write --workers 2
) else (
    "%PY%" "%KIT%\build_all.py" --only codec --book %BOOK% --write
)
if errorlevel 1 (
    echo [ERROR] PDF build failed. See messages above.
    pause
    exit /b 1
)

echo [4/4] Adding PDF metadata ...
"%PY%" books\build\stamp_meta.py
if errorlevel 1 (
    echo [ERROR] PDF metadata step failed.
    pause
    exit /b 1
)

:done
echo.
echo Done. PDFs are in output\, site entry is index.html.
pause
