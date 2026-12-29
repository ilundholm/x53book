@echo off
rem Opens the draft textbook in your browser. Leave this window open while you read; close it when you are done.
cd /d "%~dp0output\web" || (echo The book has not been built yet. Run python build.py first. & pause & exit /b 1)
start "" http://127.0.0.1:8153/index.html
python -m http.server 8153 --bind 127.0.0.1
