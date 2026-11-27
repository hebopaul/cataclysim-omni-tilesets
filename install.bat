@echo off
rem Installs the tilesets in this collection into the Cataclysm: DDA game this folder is in.
rem Put this folder inside your game folder (or its gfx folder), then double-click this file.
rem Uses your Python, or installs one locally in .python on the first run if there is none.
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0engine\run.ps1" %*
pause
