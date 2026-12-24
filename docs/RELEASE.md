# AgriSense 0.1.8 · local preview

| File in dist/windows | SHA-256 |
|---|---|
| AgriSense-0.1.8.zip | 5F8BCFCECD7E770C4F6C8D0384E383BF54A20C0097E32645DEC7FBEC34A839D8 |
| AgriVisionAI/AgriVisionAI.exe | D8BF15423B3FFA917A299C533BDF17133863DD423D57146D4B48B92896347DFE |
| AgriVisionAI-Setup-x64.exe | 8531AB57D88AA03C01DA19F4B5848DBA02E15CBFA3074044F97BEF41D721A5E2 |

Unsigned local build of 2026-12-25. On this computer setup filled an empty folder, refused an occupied one, and removing the program kept every run, review and setting. Going back to 0.1.7 and forward again worked. scripts/lifecycle.py repeats these checks. A clean Windows account, signing and redistribution review are still open.

The build scripts run in the PowerShell included with Windows. The interface keeps its blue, orange and white colours with new roles: blue header, white page, navy side panel and orange actions. An open window now follows a live Windows light or dark change.

## Previous release notes

# AgriSense 0.1.7 · local preview

The installer and portable ZIP stay inside the D: project. Keep the setup EXE beside the matching ZIP. Both Windows executables are unsigned.

| File in dist/windows | SHA-256 |
|---|---|
| AgriSense-0.1.7.zip | BA9B900AF96D19AF3C56EEB1CD4A6666ADAB05B46AAA0ECB8578410F41A9C58E |
| AgriVisionAI/AgriVisionAI.exe | EE551DC52FB8E1A3F1C4A24E032620166C4F0C74FC3DBCEAF46ACD403B1D1573 |
| AgriVisionAI-Setup-x64.exe | 7B5510D36C4D687FB4BD62E5456146AEC39EB9BD41CE7F069262B8A0A527E6B8 |

The guide contains the current numbered annotations and light, dark and narrow screenshots. The build validates screenshot bytes and local documentation links before generating the installer. The detector weights and review format are unchanged. [Guide](HOW_TO_USE.md)

## Previous package

# AgriSense 0.1.6 · local preview

The intended repository is Funkevi/agrisense. Publication is handled separately. There is no public release link yet.

| Local file in dist/windows | SHA-256 |
|---|---|
| AgriSense-0.1.6.zip | AACC4CA472196CEE931DFF20FF0ED1F20D28B424F7C04F2F8AD2F10D30BBC987 |
| AgriVisionAI/AgriVisionAI.exe | 0AA137D61DFB463882B6B2B1E6965680AB6C2860CFDF315C36B2873855C5D322 |
| AgriVisionAI-Setup-x64.exe | 77BA64B874861E7D5A53D624FB166B922E15C2626B64D27D429FB27676776058 |

Unsigned local builds. The installer needs the matching ZIP beside it and refuses an existing installation. The executable needs the adjacent runtime. User data and runs are separate from the package. This is an original .NET launcher and extraction installer for the D-only pilot. It provides no registry registration, signing, automatic updates or registered uninstall.

Build from a clean destination after [source setup](../README.md) using packaging/windows/build.ps1. Do not deploy outside the project. Redistribution review, clean-machine testing and operational validation remain open.

### Development-host regression

The same ZIP launched from a freshly extracted, D-only folder named Portable preview. Setup refused an invalid ZIP and preserved the current installation when the target was occupied. The 0.1.6 installed replay and portable capture succeeded. The repository guide screenshots were refreshed after packaging. The guide images bundled in the ZIP predate that capture. Both executables report NotSigned. Package checksums and relative documentation links passed.
The 0.1.5 backup and current 0.1.6 installation both launched on the development host. The review database and preference file retained the same SHA-256 after the backup launch. This exercised the saved backup with the active installation left in place.

