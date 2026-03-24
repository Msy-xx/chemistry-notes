@echo off
echo Starting MkDocs local server...
echo.

cd /d "C:\Users\14270\.openclaw\workspace-html"

echo Syncing workspace files...
call sync.bat

echo.
echo Server starting at http://127.0.0.1:8080
echo Press Ctrl+C to stop
echo.

mkdocs serve --dev-addr=127.0.0.1:8080 --watch docs/

pause