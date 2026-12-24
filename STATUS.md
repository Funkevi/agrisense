# AgriSense 0.1.8 · 2026-12-25

Built, installed and checked on this computer. See [release notes](docs/RELEASE.md) and the [checklist](docs/acceptance.md). Open work needs a clean Windows account or outside data, as listed there.

## Earlier status

# AgriSense 0.1.6 · 2026-12-23

Local preview installed at installed/AgriVisionAI.exe. The 0.1.5 installation is retained under .local/installed-015. No project build or inference job was active on resumption. Free shared disk was 47.39 GiB at resumption and 44.82 GiB after the portable test. All build, runtime, temp, and replay outputs were placed in this project on D:.

The installed replay f0edc1b3a1ef4f99bfe290a0d148965f reproduced the expected 132-row CSV digest. Three new parent photos added 60 real paired patches to the evaluation. The existing model made 71 of 293 beet matches and 135 of 311 weed matches at IoU 0.50 on those photos. Parent-level results show large variation. G3 remains the last complete end-to-end milestone. The detector and release still have open gates.

Review boxes now show the numbers used in the correction dialog. The dialog test confirmed Escape, save of a provider finding, undo, and export. Conflict replay passed. The development host passed setup, replay, installed capture, relocated portable launch, refusal to overwrite an existing installation, and invalid archive rejection. Both executables are unsigned. The clean-host matrix and redistribution review are pending. [Checks and blockers](docs/acceptance.md) · [Release evidence](docs/RELEASE.md).

Reproduce the current check from the project folder by dot-sourcing scripts/bootstrap.ps1 and running the following commands.

```powershell
& .\.local\envs\geoai\python.exe scripts/verify.py
& .\.local\envs\geoai\python.exe scripts/evaluate.py --run f0edc1b3a1ef4f99bfe290a0d148965f
```

The benchmark is source-photo-separated within one archive. Operational evaluation still needs run and field metadata, verified physical overlap, independent fields, agreed error limits and reviewed labels. Hectares, scouting routes and multispectral features need verified scale, georeferenced coverage, permitted gates and paths, effort logs, and paired RGB/NIR inputs. The full detector and service profile remain unimplemented. Clean-account testing needs a dedicated Windows test account or machine with the agreed D: project layout. No publication was performed.

## Prior checkpoint

# AgriSense 0.1.5 · 2026-12-22

Current installation verified on this development host. Start installed\AgriVisionAI.exe from D:\Chatgpt projects\AgriVision-AI. The 0.1.3 installation is backed up under .local/installed-013. No publication. Original prompt hash unchanged.

The interrupted download was a DNS failure. The authorized HTTPS retry and subsequent range hash checks succeeded. No duplicate process was active at resume. 55.9 GiB disk and 2.85 GiB RAM available at preflight. Sequential CPU work only. Discovery used a fixed parent split. [Results](docs/VALIDATION.md) and [checksums](docs/RELEASE.md).

Installed run e28a0c3272a04b4a9db86abadc17b4d3. All-weed collapse resolved in this experiment, with only 15/111 beet and 80/104 weed annotations matched on one reserved photo. No operational or cross-field claim. Two training parents contributed 297 boxes. The viewer shows the original 12-patch subset. Verified the 0.1.5 installer, replay, CSV digest, review conflict round trip and light, dark and narrow captures. Qt reported graphics fallback. The last complete end-to-end milestone remains G3.

Next action from the project folder, after dot-sourcing scripts/bootstrap.ps1, is & .\.local\envs\geoai\python.exe scripts/evaluate.py to reproduce the parent diagnostic. For a clean data setup run scripts/fetch.ps1 then scripts/groups.ps1 before the pilot. New evaluation requires independent parent and field evidence. Plan 1–2 engineering days for additional UI and clean Windows tests when a clean account is available, 3–5 days for independent group audit after camera and overlap metadata arrive, and several weeks for remaining geospatial work after access, scale and survey evidence. No reliable field completion date yet.

## Historical log through 0.1.3

# AgriSense · local development handoff

Revision 3 SHA-256 564E81FB81C817D892A2C9DA70E9ADBF58BE36FD82B15C0C75E7857D42D25327. Internal folder AgriVision-AI and executable names retained. Local preview 0.1.3, unpublished. Intended repository Funkevi/agrisense.

## Resume

Working directory D:\Chatgpt projects\AgriVision-AI. Open installed\AgriVisionAI.exe to inspect the most recent completed run. Expect G0022035_b_0_0 with 14 annotations. For the next evidence check run

```powershell
. .\scripts\bootstrap.ps1
& .\.local\envs\geoai\python.exe scripts/verify.py
& .\.local\envs\geoai\python.exe scripts/compare.py
```

Latest installed run b51650f513ac44b48938dc0bc1dacb5e reproduced the source export from 03483ef688724e33a3dab4628dfd817c. The last fully demonstrated product milestone is G3, a repeatable first result. G2 independent preparation remains blocked. G4 through G7 have partial evidence only. G8 is blocked.

## Evidence and failures

- Validated 12 1280 × 1280 PaimioSB2023 patches from G0022035, 17 beet and 94 weed boxes. Check [data](docs/DATA_CARD.md) and [results](docs/VALIDATION.md). One group only. No unique plant counts, hectare estimates, field planning or validated accuracy.
- The baseline produced 132 weed candidates and no beet candidates. Weighting beet labels recovered some matches but lost more weed matches. Study reports/comparison-095ab0d745f54645af5d99ac9dc966ea/study.json. No model approved.
- Initial DNS and timeout failures recovered with HTTPS retries. Label MD5 verified, image ranges only. Windows Store Python alias skipped. Project-local embedded Python and wheels verified. First compiler invocation misread slash paths. Rebuilt with Windows paths. Qt initially failed in restricted launch, then rendered on the host with graphics fallback. UI test bridge changed to JSON serialization.
- Browser storage and fallback, 200% zoom, 360 px desktop theme relaunch, read-only web page, review conflict replay, installer and portable capture tested. Setup, pilot and installed capture returned 0. Prior local installation preserved in .local/installed-012. No public push. [Checksums](docs/RELEASE.md) and [ledger](docs/acceptance.md).
- Windows NT 10.0.26300, PowerShell 7.7.0, Intel family 6 model 154. Hardware inventory via CIM was denied. GPU, driver and physical memory not confirmed. CPU only. Free space began at 83.56 GiB and was 56.67 GiB at later check on the shared drive. Measured project 3.89 GiB including backups, below the 10 GiB cap. Paths in reports/doctor.txt.

## Next work and rough estimates

1. One to two engineering days for input hardening, native error states, real editor interaction, remaining UI and packaging regression checks. Clean-account Windows testing and third-party redistribution review required before sharing binaries.
2. Three to five engineering days for more parent groups, annotation audit and independently grouped baseline comparisons once camera, run and overlap metadata are verified. Additional training hardware and budget require a separate decision.
3. Several weeks for the remaining detector, masks, mapping, offline field review and route work after authorized imagery, accessible fields, gates, paths, surveys and reviewer availability. Field validation duration is unknown.

Skipped PyTorch and large training jobs to avoid shared-load contention. GIS libraries, QGIS, OR-Tools, Agriculture-Vision and field integrations await eligible evidence. No PostgreSQL, cloud, Docker or server mode for this local pilot. The launcher and ZIP installer use the available .NET compiler instead of PyInstaller and Inno Setup. No signing certificate, clean host, reviewed redistribution bundle or final farms. No unrestricted release authorized.
