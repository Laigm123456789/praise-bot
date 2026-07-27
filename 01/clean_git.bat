@echo off
echo === 清理 Git 相关文件 ===

:: 删除可能的 Git 安装目录
if exist "C:\Program Files\Git" (
    echo 删除: C:\Program Files\Git
    rmdir /s /q "C:\Program Files\Git"
)

if exist "C:\Program Files (x86)\Git" (
    echo 删除: C:\Program Files (x86)\Git
    rmdir /s /q "C:\Program Files (x86)\Git"
)

if exist "C:\Git" (
    echo 删除: C:\Git
    rmdir /s /q "C:\Git"
)

if exist "%USERPROFILE%\AppData\Local\Programs\Git" (
    echo 删除: %USERPROFILE%\AppData\Local\Programs\Git
    rmdir /s /q "%USERPROFILE%\AppData\Local\Programs\Git"
)

:: 清理下载缓存
if exist "%TEMP%\git-installer.exe" (
    echo 删除: %TEMP%\git-installer.exe
    del /f /q "%TEMP%\git-installer.exe"
)

if exist "%TEMP%\MinGit.zip" (
    echo 删除: %TEMP%\MinGit.zip
    del /f /q "%TEMP%\MinGit.zip"
)

if exist "%TEMP%\PortableGit.zip" (
    echo 删除: %TEMP%\PortableGit.zip
    del /f /q "%TEMP%\PortableGit.zip"
)

if exist "%TEMP%\nodejs-installer.msi" (
    echo 删除: %TEMP%\nodejs-installer.msi
    del /f /q "%TEMP%\nodejs-installer.msi"
)

if exist "%TEMP%\node-v20.18.1-win-x64.zip" (
    echo 删除: %TEMP%\node-v20.18.1-win-x64.zip
    del /f /q "%TEMP%\node-v20.18.1-win-x64.zip"
)

echo === 清理完成 ===
pause