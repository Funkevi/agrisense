# AgriSense

See which plants a detector missed or mislabelled in real sugar beet photos, and correct the labels by hand.

![Version](https://img.shields.io/badge/version-0.1.8-FF973D) ![Platform](https://img.shields.io/badge/platform-Windows%20x64-1458C8) ![Python](https://img.shields.io/badge/python-3.11.9-1458C8) ![Data](https://img.shields.io/badge/data-real%20field%20photos-09254A) ![Works offline](https://img.shields.io/badge/works-offline-09254A)

![AgriSense showing human labels for sugar beets and weeds on a field photo](docs/images/overview.png)

> [!NOTE]
> This is a research preview. The repository holds the source code, tests and documentation. There is no app download yet. The detector is experimental and unreliable on new photos, so do not use it for spraying, plant counts or any other field decision.

[Demo](#demo) · [Features](#features) · [Screenshots](#screenshots) · [Results](#results) · [Proof](#proof) · [Architecture](#architecture) · [Get started](#get-started) · [Limits](#limits) · [Credits](#credits)

## Demo

![Animated preview of AgriSense running on three datasets, at double speed](demo/preview.gif)

**[Download the full video](https://github.com/Funkevi/agrisense/raw/main/demo/agrisense-demo.mp4)** (mp4, 4:38, 18 MB, no sound) or see [all 25 screenshots](demo/README.md).

| Photos | Used in training | Beets found | Weeds found |
|---|---|---:|---:|
| PaimioSB2023, Finland, 12 crops | Yes. The app's own sample | 12 of 17 | 71 of 94 |
| PhenoBench drone photos, May and June 2020, 12 photos | No | **44 of 114** | **0 of 75** |
| Sugar Beets 2016 robot photos, 23 May 2016, 12 photos | No | **12 of 31** | **1 of 69** |

**The detector does not work well on new fields yet.** It drew 143 beet boxes on the PhenoBench photos and 128 on the robot photos, so most of its boxes there were wrong too.

The app is built for one fixed sample. The other photos ran in separate copies with the sample settings changed. Training and detection were left as they are, and nothing was tuned on the new photos.

## Features

- **Three views of one photo.** Switch between the original, the human labels and the detector's guesses.
- **Beets and weeds at a glance.** Sugar beets are blue, weeds are orange, and every box is lettered too.
- **Correct a label.** Mark a box as sugar beet, weed or uncertain. The original label is never changed.
- **Reviews with history.** Undo adds an entry instead of deleting one, and all reviews export to CSV.
- **A detector built from scratch.** It is written in plain Python and trained only on this project's photos, with no outside model.
- **Private by design.** Photos, reviews and settings stay on your computer.

## Screenshots

| The original photo | The detector's guesses |
|---|---|
| ![Sugar beet field photo without any boxes](docs/images/input.png) | ![Detector boxes over the same photo in the dark theme](docs/images/results.png) |
| One 1280 × 1280 crop with nothing drawn on it. | 15 guesses on a photo with 14 labels: 1 beet and 14 weeds. This photo was used in training. |

More: [small screen](docs/images/mobile.png)

## Results

The project uses 132 labelled crops from 7 field photos taken in Paimio, Finland. The detector was trained on 3 photos and scored on the other 4. A plant counts as found when the detector's box overlaps the label by at least half and has the right type.

| Photo | Beets found | Weeds found |
|---|---:|---:|
| G0022111 | 43 of 94 | 62 of 94 |
| G0022239 | 54 of 112 | 81 of 107 |
| G0022373 | 50 of 87 | 68 of 110 |
| G0022428 | **0 of 111** | 90 of 104 |
| **All four** | **147 of 404 (36%)** | **301 of 415 (73%)** |

**Known failure:** the detector found no beets at all in photo G0022428. It also drew 789 weed boxes across the four photos to find those 301 weeds, so more than half of its weed boxes matched no label.

Compared with version 0.1.7 on the same photos, beets found rose from 86 to 147 and weeds from 215 to 301. On G0022428, beets fell from 15 to 0. These four photos had been scored in earlier versions, so this is a diagnostic and not an independent test. [All figures as JSON](docs/detector-0.1.8.json)

## Proof

These checks run on the real field photos, not on made-up data.

| Claim | Evidence | Last run |
|---|---|---|
| The scores above are right | The evaluation was run again and gave exactly the published figures | 25 Dec 2026 |
| The saved run is intact | 12 photo crops, 111 labels and every output checksum match | 25 Dec 2026 |
| Training and scoring photos are separate | The evaluation stops if a photo crop appears twice or the training list does not match the detector | 25 Dec 2026 |
| Reviews are safe | A review was saved and reopened, and a conflicting older edit was kept as a conflict | 25 Dec 2026 |
| Setup is safe | Installing, refusing to overwrite, removing and rolling back all kept the user's reviews and runs | 25 Dec 2026 |
| It copes with trouble | Cancelled training, a locked database and a missing photo were all handled | 25 Dec 2026 |

**Overall status:** 22 of 33 acceptance checks are verified, 2 are pending, 7 are blocked by missing outside evidence and 2 failed. The failures are kept on record. See the [full checklist](docs/acceptance.md), the [validation record](docs/VALIDATION.md) and the [build checksums](docs/RELEASE.md).

## Architecture

```mermaid
flowchart TB
  A["PaimioSB2023<br/>field photos and labels"]
  B["fetch.ps1, groups.ps1<br/>download and checksum"]
  C["pilot.py<br/>pair photos with labels"]
  D["detector.py<br/>find green areas, then<br/>score soil, beet or weed"]
  E[("image_detections.csv<br/>catalog.sqlite<br/>photos and trained model")]
  F["view.py<br/>desktop window"]
  G["Browser page<br/>read only"]
  H[("reviews.sqlite<br/>review history")]
  I["expert_reviews.csv"]
  K["evaluate.py, crossval.py<br/>detector scores"]
  A -->|download once| B
  B -->|verified files| C
  C -->|3 training photos| D
  C -->|labels| E
  D -->|guesses| E
  E -->|hashes checked on open| F
  E --> G
  F <-->|add or undo a review| H
  H -->|export| I
  B -->|4 separate photos| K
  D --> K
  classDef blue fill:#1458C8,stroke:#09254A,color:#FFFFFF
  classDef navy fill:#09254A,stroke:#1458C8,color:#FFFFFF
  classDef orange fill:#FF973D,stroke:#BA4800,color:#071A33
  classDef plain fill:#FFFFFF,stroke:#1458C8,color:#09254A,stroke-dasharray:4 3
  class A,B,C,D blue
  class E,H navy
  class F,G,I orange
  class K plain
```

Blue is input and processing, navy is saved data, and orange is what you open. Dashed boxes are scoring tools outside the app.

| Part | File | What it does |
|---|---|---|
| Download | [fetch.ps1](scripts/fetch.ps1), [groups.ps1](scripts/groups.ps1) | Gets only the needed parts of the public archive and checks them |
| Preparation | [pilot.py](src/pilot.py) | Pairs each photo with its labels, trains the detector and saves a run |
| Detector | [detector.py](src/detector.py) | Finds plant-coloured areas at six greenness levels and scores each one |
| Desktop app | [view.py](src/view.py) | Shows photos and boxes, and keeps reviews |
| Interface | [index.html](web/index.html) | Photo, Labels and Baseline views |
| Scoring | [evaluate.py](scripts/evaluate.py), [crossval.py](scripts/crossval.py) | Measures the detector on separate photos |
| Windows app | [App.cs](packaging/windows/App.cs) | Launcher and installer |

**How the detector works**

1. It shrinks the photo to 160 × 160 and marks areas that are greener than the soil.
2. Each area is described by 69 numbers, such as colour, size, edges and surroundings.
3. A small neural network with 16 hidden units scores it as soil, sugar beet or weed.
4. When boxes overlap too much, only the best one is kept.

**Design choices**

- There is no server. The app reads files on your computer.
- Settings were chosen using the training photos only, never the four scoring photos.
- Reviews are kept apart from the photos and labels, so reviewing cannot change the evidence.

More detail in the [architecture document](docs/ARCHITECTURE.md) and [model card](docs/MODEL_CARD.md).

**Built with** Python 3.11.9, Pillow 11.3.0, PySide6 6.8.3, SQLite, plain HTML, CSS and JavaScript, and a small C# launcher. [Exact packages and checksums](dependencies.lock.json)

## Get started

You need Windows x64, Git, PowerShell, .NET Framework 4.8, a D: drive and 4 GiB of free space. The scripts only run from the exact folder below. Internet access is needed for setup and download.

```powershell
git clone -c core.autocrlf=false https://github.com/Funkevi/agrisense.git "D:\Chatgpt projects\AgriVision-AI"
Set-Location "D:\Chatgpt projects\AgriVision-AI"
. .\scripts\bootstrap.ps1
.\scripts\setup.ps1                                       # private Python, nothing installed system-wide
.\scripts\fetch.ps1                                       # labels and the first photo
.\scripts\groups.ps1                                      # the other photos
& .\.local\envs\geoai\python.exe src/pilot.py pilot       # train, detect and save a run
& .\.local\envs\geoai\python.exe src/view.py              # open the app
```

| To do this | Run |
|---|---|
| Check the saved run | `& .\.local\envs\geoai\python.exe scripts/verify.py` |
| Score the detector again | `& .\.local\envs\geoai\python.exe scripts/evaluate.py` |
| View without the app | Open `index.html` in the new `runs` folder |

Setup on a second computer has not been tested yet. The [user guide](docs/HOW_TO_USE.md) has the full walkthrough.

## First walkthrough

1. Pick **G0022035_b_0_0** and choose **Photo** to see the original.
2. Choose **Labels**. B is sugar beet and W is weed.
3. Choose **Baseline** to see the detector's guesses and compare them with the labels.
4. Choose **Review label**, match the box number, and record what you can support.
5. **Undo review** withdraws it and keeps the history. **Export reviews** saves a CSV.

## Project layout

```text
demo/        video and screenshots from runs on three datasets
docs/        guide, architecture, validation, checklist, scores, screenshots
packaging/   Windows launcher and installer source
scripts/     setup, download, scoring and automated checks
src/         preparation, detector and desktop window
web/         interface shared by the desktop app and browser
```

Folder and program names keep the project's original name, AgriVision-AI.

## Limits

- The app's own photos come from one public collection at one place. On 24 photos from two other collections it found 56 of 145 beets and 1 of 144 weeds, see [Demo](#demo).
- The photos have no location or scale. The app cannot give hectares, plant density or routes.
- Some crops may overlap on the ground, so labels do not add up to a plant count.
- The detector's scores are not probabilities.

## Troubleshooting

| What you see | What to try |
|---|---|
| Empty view | Run `fetch.ps1`, `groups.ps1` and then `src/pilot.py pilot`. |
| No review file | Save at least one review in the desktop app first. |
| Wrong root | Move the project to the exact folder shown in [Get started](#get-started). |

## Documentation

[User guide](docs/HOW_TO_USE.md) · [Architecture](docs/ARCHITECTURE.md) · [Validation](docs/VALIDATION.md) · [Checklist](docs/acceptance.md) · [Data card](docs/DATA_CARD.md) · [Model card](docs/MODEL_CARD.md) · [Decisions](docs/decisions.md) · [Release notes](docs/RELEASE.md) · [Origins](ORIGIN.md)

## Credits

Photos and labels: Victor Bloch, [PaimioSB2023](https://zenodo.org/records/10716274), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). AgriSense crops the photos and draws boxes over them. The author has not endorsed this app.

The demo also shows University of Bonn photos from [PhenoBench](https://www.phenobench.org/) and [Sugar Beets 2016](https://www.ipb.uni-bonn.de/data/sugarbeets2016/), both [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), resized and with boxes drawn over them. The demo video and those pictures are shared under the same licence.

No licence has been chosen for the source code yet, so please ask before reusing it. Libraries keep their own licences. See [origins](ORIGIN.md).
