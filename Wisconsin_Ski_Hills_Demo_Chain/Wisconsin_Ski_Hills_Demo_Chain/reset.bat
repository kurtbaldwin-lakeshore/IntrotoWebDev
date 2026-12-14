@echo off
REM Usage: reset.bat LP7\DT7_2_Class_ID_Selectors_Specificity
if "%~1"=="" (echo Give a DT folder & exit /b 1)
if not exist "%~1\starter" (echo No starter folder in %~1 & exit /b 1)
rmdir /s /q "%~1\demonstrate"
xcopy "%~1\starter" "%~1\demonstrate" /e /i /q >nul
echo Reset %~1\demonstrate from starter
