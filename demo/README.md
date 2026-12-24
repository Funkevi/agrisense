# AgriSense demo

![Animated preview of AgriSense running on three datasets, at double speed](preview.gif)

**[Download the full video](https://github.com/Funkevi/agrisense/raw/main/demo/agrisense-demo.mp4)** (mp4, 4:38, 18 MB, no sound) · [Back to the project](../README.md)

## What was run

| Photos | Used in training | Beets found | Weeds found |
|---|---|---:|---:|
| PaimioSB2023, Finland, 12 crops | Yes. The app's own sample | 12 of 17 | 71 of 94 |
| PhenoBench drone photos, May and June 2020, 12 photos | No | **44 of 114** | **0 of 75** |
| Sugar Beets 2016 robot photos, 23 May 2016, 12 photos | No | **12 of 31** | **1 of 69** |

**The detector does not work well on new fields yet.** It drew 143 beet boxes on the PhenoBench photos and 128 on the robot photos, so most of its boxes there were wrong too.

## How it was made

Recorded on 25 December 2026. The app is built for one fixed sample. The other photos ran in separate copies with the sample settings changed. Training and detection were left as they are, and nothing was tuned on the new photos. The new photos needed a small reader. They were enlarged to 1280 × 1280 pixels, the robot photos after cropping to a square. Their label boxes were made from the datasets' own plant masks, leaving out specks under 12 pixels.

The windows and clicks are real. The pointer, captions and title cards were added by the recorder, and sped-up waits carry a "Time-lapse" label. There is no sound.

## Screenshots

### PaimioSB2023, Finland, 12 crops

| | |
|---|---|
| ![AgriSense, PaimioSB2023, Finland, 12 crops: training, detection and the score](screenshots/paimio-00-run.png) | ![AgriSense, PaimioSB2023, Finland, 12 crops: the labels on the first crop](screenshots/paimio-01-overview.png) |
| Training, detection and the score | The labels on the first crop |
| ![AgriSense, PaimioSB2023, Finland, 12 crops: the original photo](screenshots/paimio-02-first-photo.png) | ![AgriSense, PaimioSB2023, Finland, 12 crops: the labels](screenshots/paimio-03-first-labels.png) |
| The original photo | The labels |
| ![AgriSense, PaimioSB2023, Finland, 12 crops: what the detector found](screenshots/paimio-04-first-baseline.png) | ![AgriSense, PaimioSB2023, Finland, 12 crops: another crop from the same photo](screenshots/paimio-05-another.png) |
| What the detector found | Another crop from the same photo |
| ![AgriSense, PaimioSB2023, Finland, 12 crops: choosing a label to review](screenshots/paimio-06-review-box.png) | ![AgriSense, PaimioSB2023, Finland, 12 crops: recording a second opinion](screenshots/paimio-07-review-decision.png) |
| Choosing a label to review | Recording a second opinion |
| ![AgriSense, PaimioSB2023, Finland, 12 crops: the saved review](screenshots/paimio-08-history.png) | ![AgriSense, PaimioSB2023, Finland, 12 crops: why field maps are not offered](screenshots/paimio-09-limits.png) |
| The saved review | Why field maps are not offered |
| ![AgriSense, PaimioSB2023, Finland, 12 crops: dark theme](screenshots/paimio-10-dark.png) |  |
| Dark theme |  |

Data: Victor Bloch, [PaimioSB2023](https://zenodo.org/records/10716274), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

### PhenoBench drone photos, May and June 2020, 12 photos

| | |
|---|---|
| ![AgriSense, PhenoBench drone photos, May and June 2020, 12 photos: training, detection and the score](screenshots/phenobench-00-run.png) | ![AgriSense, PhenoBench drone photos, May and June 2020, 12 photos: the original photo](screenshots/phenobench-01-first-photo.png) |
| Training, detection and the score | The original photo |
| ![AgriSense, PhenoBench drone photos, May and June 2020, 12 photos: the labels](screenshots/phenobench-02-first-labels.png) | ![AgriSense, PhenoBench drone photos, May and June 2020, 12 photos: what the detector found](screenshots/phenobench-03-first-baseline.png) |
| The labels | What the detector found |
| ![AgriSense, PhenoBench drone photos, May and June 2020, 12 photos: another photo](screenshots/phenobench-04-second-photo.png) | ![AgriSense, PhenoBench drone photos, May and June 2020, 12 photos: its labels](screenshots/phenobench-05-second-labels.png) |
| Another photo | Its labels |
| ![AgriSense, PhenoBench drone photos, May and June 2020, 12 photos: what the detector found there](screenshots/phenobench-06-second-baseline.png) |  |
| What the detector found there |  |

Data: University of Bonn, [PhenoBench](https://www.phenobench.org/), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

### Sugar Beets 2016 robot photos, 23 May 2016, 12 photos

| | |
|---|---|
| ![AgriSense, Sugar Beets 2016 robot photos, 23 May 2016, 12 photos: training, detection and the score](screenshots/sugarbeets2016-00-run.png) | ![AgriSense, Sugar Beets 2016 robot photos, 23 May 2016, 12 photos: the original photo](screenshots/sugarbeets2016-01-first-photo.png) |
| Training, detection and the score | The original photo |
| ![AgriSense, Sugar Beets 2016 robot photos, 23 May 2016, 12 photos: the labels](screenshots/sugarbeets2016-02-first-labels.png) | ![AgriSense, Sugar Beets 2016 robot photos, 23 May 2016, 12 photos: what the detector found](screenshots/sugarbeets2016-03-first-baseline.png) |
| The labels | What the detector found |
| ![AgriSense, Sugar Beets 2016 robot photos, 23 May 2016, 12 photos: another photo](screenshots/sugarbeets2016-04-second-photo.png) | ![AgriSense, Sugar Beets 2016 robot photos, 23 May 2016, 12 photos: its labels](screenshots/sugarbeets2016-05-second-labels.png) |
| Another photo | Its labels |
| ![AgriSense, Sugar Beets 2016 robot photos, 23 May 2016, 12 photos: what the detector found there](screenshots/sugarbeets2016-06-second-baseline.png) |  |
| What the detector found there |  |

Data: University of Bonn, [Sugar Beets 2016](https://www.ipb.uni-bonn.de/data/sugarbeets2016/), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

The video, the preview and the University of Bonn pictures are shared under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), the licence of that data.
