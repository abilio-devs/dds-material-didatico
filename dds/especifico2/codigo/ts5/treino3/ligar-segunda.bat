@echo off
chcp 65001 > nul
cd /d "%~dp0"
java -Dstdout.encoding=UTF-8 -jar helpdesk-treino-3.jar segunda
pause
