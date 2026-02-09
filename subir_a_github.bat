@echo off
echo ========================================================
echo   SUBIENDO ODOO 19 A GITHUB (REPO: ryldo/odoo-19)
echo ========================================================
echo.
echo 1. Asegurando que todos los archivos esten agregados...
git add .

echo.
echo 2. Creando el Commit (Guardando cambios)...
git commit -m "Respaldo Total: Odoo 19 + Modulos + DB Upgrade"

echo.
echo 3. Configurando Repositorio Remoto...
git branch -M main
git remote remove origin 2>nul
git remote add origin https://github.com/ryldo/odoo-19.git

echo.
echo 4. Subiendo a GitHub (Push)...
echo    NOTA: Si es la primera vez, te pedira credenciales en una ventana emergente.
git push -u origin main

echo.
echo ========================================================
echo   PROCESO COMPLETADO
echo ========================================================
pause
