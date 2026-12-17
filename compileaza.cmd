@echo off
setlocal
set "VCTOOLS=%ProgramFiles(x86)%\Microsoft Visual Studio\18\BuildTools\VC\Auxiliary\Build\vcvars64.bat"

if not exist "%VCTOOLS%" (
    echo Lipseste componenta C++ din Visual Studio Build Tools 2026.
    echo Instaleaza MSVC x64/x86 si Windows SDK, apoi ruleaza din nou.
    exit /b 1
)

call "%VCTOOLS%" >nul
if errorlevel 1 exit /b 1

pushd "%~dp0"
if not exist "build" mkdir "build"
cl /nologo /std:c++17 /EHsc /W4 /utf-8 /Fe"build\motor_wordle.exe" /Fo"build\wordle.obj" "cpp\wordle.cpp"
set "compile_result=%ERRORLEVEL%"
popd
exit /b %compile_result%
