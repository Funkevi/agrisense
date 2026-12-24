# AgriSense

Which plants did the detector miss or misclassify? AgriSense lets you compare real sugar beet photographs with human annotations and a small experimental detector, one patch at a time.

![AgriSense showing provider labels on a Paimio sugar beet patch](docs/images/overview.png)

**Windows x64 local preview · 0.1.8** · [Illustrated guide](docs/HOW_TO_USE.md) · [Release notes](docs/RELEASE.md) · [Validation](docs/VALIDATION.md)

**Local start** · No public download yet. This repository holds the source code and documentation. The app packages and source data are not included. From the prepared project folder run `.\installed\AgriVisionAI.exe`. The setup EXE needs the matching ZIP. The portable ZIP runs after extraction. Keep its runtime folder alongside the executable.

[Five-minute walkthrough](#first-walkthrough) · [Troubleshooting](#help) · [Reproduce the pilot](#reproduce-the-pilot)

## First walkthrough

Open **AgriVisionAI.exe** in the project's installed folder. The original filename is retained for compatibility. For a new setup, follow the [installation steps](docs/HOW_TO_USE.md).

1. Select **G0022035_b_0_0** and choose **Photo** to see the original RGB image.
2. Choose **Labels**. B marks sugar beet and W marks weeds. Match the number beside a box to the entry in **Review label**.
3. Choose **Baseline**. The first patch has 14 annotations and 15 candidates. Compare their positions. On four separate photos the detector found 147 of 404 beets and 301 of 415 weeds, and on one of them it missed every beet. Totals alone say nothing about accuracy.

4. In **Theme** choose Light, Dark or System. Your patch stays selected.
5. Use **Review label** to record a supported finding. **Export reviews** saves expert_reviews.csv in the runtime subfolder shown below the viewer. The detections file is in the run folder.

![AgriSense dark theme with candidate boxes over the same image](docs/images/results.png)

## Reproduce the pilot

Use Windows PowerShell 5.1 or PowerShell 7 on Windows x64 with .NET Framework 4.8. The working directory is fixed to D:\Chatgpt projects\AgriVision-AI. Allow 4 GiB of free space. First setup and data acquisition need HTTPS access. Existing runs work offline.

```powershell
Set-Location -LiteralPath 'D:\Chatgpt projects\AgriVision-AI'
. .\scripts\bootstrap.ps1
.\scripts\setup.ps1
.\scripts\fetch.ps1
.\scripts\groups.ps1
& .\.local\envs\geoai\python.exe src/pilot.py pilot
& .\.local\envs\geoai\python.exe scripts/verify.py
& .\.local\envs\geoai\python.exe src/view.py
```

The pilot prints a run directory. Open its index.html for read-only web review. Keep the JPEGs alongside it. Desktop reviews and preferences remain local. There is no upload, remote inference or external map service.

```mermaid
flowchart LR
    A[Paimio images and labels] --> B[Pair and validate]
    B --> C[CPU baseline]
    C --> D[Detection CSV]
    B --> E[AgriSense viewer]
    C --> E
    E --> F[Local review history]
```

The [architecture](docs/ARCHITECTURE.md) describes the runtime and storage boundaries. A randomly initialized [classifier](docs/MODEL_CARD.md) trains on 496 labeled boxes from three parent photos. The 12 crops may overlap. Predictions have no independent performance estimate. Missing location, ground scale and access evidence prevent area measurement and route planning.

## Help

| Symptom | Fix |
|---|---|
| Empty view | Prepare the paired data and run the pilot. |
| No review export | Save a review in the desktop app first. |
| Missing hectares | This sample has no verified ground scale or mapped coverage. |

 Check the [input requirements and recovery steps](docs/HOW_TO_USE.md). When reporting a problem, include the selected patch and error text after removing personal details.

Source imagery and derived screenshots credit Victor Bloch, [PaimioSB2023](https://zenodo.org/records/10716274), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Crops are displayed with added overlays. See [data provenance](docs/DATA_CARD.md), [authorship and dependency terms](ORIGIN.md) and [acceptance checks](docs/acceptance.md). No public binary release or new source license is implied.

