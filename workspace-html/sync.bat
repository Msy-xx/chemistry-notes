@echo off
echo Syncing workspace to MkDocs...

set WORKSPACE_DIR=C:\Users\14270\.openclaw\workspace
set MKDOCS_DIR=C:\Users\14270\.openclaw\workspace-html\docs

echo Copying Markdown files...
robocopy "%WORKSPACE_DIR%" "%MKDOCS_DIR%" *.md *.txt /E /NJH /NJS /NDL /NC /NS > nul

echo Copying assets...
robocopy "%WORKSPACE_DIR%" "%MKDOCS_DIR%" *.png *.jpg *.jpeg *.gif *.svg *.pdf /E /NJH /NJS /NDL /NC /NS > nul

echo Sync complete!
for /f %%a in ('dir /s /b "%MKDOCS_DIR%\*" 2^>nul ^| find /c /v ""') do echo Total files: %%a