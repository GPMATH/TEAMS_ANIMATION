@echo off
cd /d "%~dp0"
if not exist native git clone https://github.com/tshino/softcam.git native
git -C native checkout 35349254167528884873e41c0b7e6b1939c74d26 || exit /b 1
msbuild native\softcam.sln /p:Configuration=Release /p:Platform=x64 /t:softcam || exit /b 1
msbuild native\examples\softcam_installer\softcam_installer.sln /p:Configuration=Release /p:Platform=x64 || exit /b 1
python -m venv .venv || exit /b 1
call .venv\Scripts\activate.bat
python -m pip install "numpy<2" pillow opencv-contrib-python==4.11.0.86 mediapipe==0.10.21 cv2-enumerate-cameras pyinstaller || exit /b 1
python -c "import mediapipe as mp,numpy as np; m=mp.solutions.selfie_segmentation.SelfieSegmentation(model_selection=1); m.process(np.zeros((288,512,3),dtype=np.uint8)); m.close()" || exit /b 1
python cam.py --test || exit /b 1
python -m PyInstaller --collect-data mediapipe --collect-all cv2_enumerate_cameras --clean --noconfirm --onefile --windowed --name GersonCam cam.py || exit /b 1
copy /y native\dist\bin\x64\softcam.dll dist\ || exit /b 1
copy /y native\examples\softcam_installer\x64\Release\softcam_installer.exe dist\ || exit /b 1
copy /y native\LICENSE* dist\
copy /y README.md dist\
for %%a in (register unregister) do echo @"%%~dp0GersonCam.exe" --%%a-user > dist\%%a.cmd
for %%a in (register unregister) do echo @"%%~dp0softcam_installer.exe" %%a "%%~dp0softcam.dll" > dist\%%a-admin.cmd
echo @start "" "%%~dp0GersonCam.exe" --demo > dist\Demo.cmd
