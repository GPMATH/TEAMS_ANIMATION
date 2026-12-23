# Gerson Cam

A live Windows x64 webcam with three eleven-second exits. Press 1 to catch Santa's sleigh and join North Pole cookie quality control, 2 to get beamed up by an alien, or 3 for a rocket countdown. Each scene returns to live automatically. Press 0 anytime. Keys work with the preview focused.

## Start here

1. Download GersonCam-x64 from a successful Windows camera run in GitHub Actions. Extract everything to a permanent folder. Demo.cmd previews the effects without accessing a webcam.
2. Use the latest build. Run register.cmd as a normal user if your organization permits user-installed cameras. This experimental option creates only current-user DirectShow entries and checks enumeration. It rolls back if enumeration fails. Run unregister.cmd from the same directory before moving the folder. The separate register-admin.cmd and unregister-admin.cmd are for IT-managed machine installation only. Older builds used register.cmd for machine installation.
3. Launch GersonCam.exe before Teams. Check the preview and click Start output. For another physical camera try GersonCam.exe 1 from a terminal instead of the default index 0.
4. In Teams Settings > Devices > Camera select Gerson Cam (DirectShow Softcam for a machine installation). Disable background effects. Test in the prejoin screen. If missing, restart Teams fully. Managed PCs and some Teams versions may restrict DirectShow devices. Windows and Teams compatibility still needs live testing.
5. Stop output ends the virtual feed. Close the app to release the webcam. Microphone stays separate.

Frames stay local until another app uses the virtual camera. The transition shrinks the entire image. No hand tracking or background capture is required.

## Build locally

Use a VS 2022 x64 Native Tools Command Prompt with Desktop development with C++, Windows SDK, Git and 64-bit Python 3.11 on PATH. Run Build.cmd from this folder. Output goes to dist. The build downloads and compiles [Softcam](https://github.com/tshino/softcam) under its MIT license. No OBS required.

For a source preview install Pillow and NumPy then run python cam.py --demo. Run python cam.py --test for frame-size smoke checks.
