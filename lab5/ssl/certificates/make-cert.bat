@echo off
setlocal

cd /d "%~dp0"

set "OPENSSL="
for /f "delims=" %%I in ('where openssl.exe 2^>nul') do (
    if not defined OPENSSL set "OPENSSL=%%I"
)

if not defined OPENSSL (
    for /f "delims=" %%I in ('where git.exe 2^>nul') do (
        if exist "%%~dpI..\usr\bin\openssl.exe" if not defined OPENSSL set "OPENSSL=%%~dpI..\usr\bin\openssl.exe"
    )
)

if not defined OPENSSL (
    echo OpenSSL was not found. Install OpenSSL or add it to PATH.
    exit /b 1
)

"%OPENSSL%" req -new -x509 -newkey rsa:2048 -nodes -keyout server-key.key -out server-cert.crt -days 365 -config server-cert.cnf