@echo off
setlocal enabledelayedexpansion
cd /d "%~dp0"
title Demo - Comptage d'EDP

echo ============================================================
echo   Demonstration : systeme de comptage d'EDP (YOLOv8)
echo ============================================================
echo.

REM --- 1. Environnement Python (cree au premier lancement) ---
if not exist ".venv\Scripts\python.exe" (
    echo Premier lancement : creation de l'environnement Python...
    python -m venv .venv
    if errorlevel 1 (
        echo.
        echo [ERREUR] Python introuvable. Installez Python 3.9+ depuis
        echo https://www.python.org/downloads/ ^(cochez "Add Python to PATH"^) puis relancez.
        echo.
        pause
        exit /b 1
    )
    echo Installation des dependances ^(plusieurs minutes la premiere fois^)...
    ".venv\Scripts\python.exe" -m pip install --upgrade pip
    ".venv\Scripts\python.exe" -m pip install -r requirements.txt
    if errorlevel 1 (
        echo [ERREUR] Echec de l'installation des dependances.
        pause
        exit /b 1
    )
)

REM --- 2. Liste des videos disponibles ---
set /a n=0
echo.
echo === Videos de test disponibles ===
for %%C in (Face Travers) do (
    for %%F in (data\videos\%%C\*.mov) do (
        set /a n+=1
        set "vid[!n!]=%%~fF"
        set "cat[!n!]=%%C"
        echo   !n!^) [%%C] %%~nxF
    )
)
if %n%==0 (
    echo Aucune video trouvee dans data\videos\.
    pause
    exit /b 1
)

REM --- 3. Choix de la video ---
echo.
set /p choix="Numero de la video a analyser (Q pour quitter) : "
if /i "!choix!"=="Q" exit /b 0
set "video=!vid[%choix%]!"
set "cat=!cat[%choix%]!"
if "!video!"=="" (
    echo Choix invalide.
    pause
    exit /b 1
)

REM --- 4. Profil de config selon le dossier (ligne verticale dans tous les cas) ---
if /i "!cat!"=="Face" (
    set "config=config\demo_face.yaml"
) else (
    set "config=config\demo_travers.yaml"
)

echo.
echo Analyse de : !video!
echo Profil      : !config!  (ligne de comptage verticale)
echo Astuce      : appuyez sur Q dans la fenetre video pour arreter.
echo.
".venv\Scripts\python.exe" scripts\run_count.py --source "!video!" --config "!config!"

echo.
echo Comptage termine. Resultats dans le dossier output\.
pause
