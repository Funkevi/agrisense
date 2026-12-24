# AgriSense 0.1.8 validation · 2026-12-24

The detector now proposes boxes at six greenness levels and scores them as soil, beet or weed. On G0022285 the old proposals overlapped fewer than half of the labeled plants. The new ones reach 71% to 93% of plants, depending on photo and class.

Settings were chosen with leave-one-photo-out runs on the three training photos only ([crossval.py](../scripts/crossval.py)): 124 of 220 beets and 127 of 276 weeds matched on photos left out of training. The four photos below were then scored once with fixed settings. Match rule as before, one-to-one at intersection over union 0.50.

| Photo | Beet matches / labels | Beet predictions | Weed matches / labels | Weed predictions | Beet AP50 | Weed AP50 |
|---|---:|---:|---:|---:|---:|---:|
| G0022111 | 43/94 | 56 | 62/94 | 212 | 0.444 | 0.471 |
| G0022239 | 54/112 | 67 | 81/107 | 225 | 0.480 | 0.583 |
| G0022373 | 50/87 | 86 | 68/110 | 105 | 0.530 | 0.601 |
| G0022428 | 0/111 | 2 | 90/104 | 247 | 0.000 | 0.615 |
| **All four** | 147/404 | 211 | 301/415 | 789 | 0.347 | 0.503 |

The 0.1.7 model matched 86 of 404 beets and 215 of 415 weeds on the same four photos.

**Failure to know about.** On G0022428 the detector found 0 of 111 beets, where 0.1.7 found 15. It predicted only 2 beets there and 247 weeds. The model is not reliable on unfamiliar photos. These four photos had been seen in earlier evaluations, so this is a diagnostic, not an independent test. They were not used to choose settings and must not be tuned on. A fix needs new labeled training photos or an independent farm. [Machine-readable results](detector-0.1.8.json)

Reproduce with `scripts/crossval.py '{"epochs": 35}'`, `src/pilot.py pilot`, `scripts/evaluate.py` and `scripts/verify.py`.

## Earlier validation

# AgriSense 0.1.5 · 2026-12-22

The class list confirms 0 SugarBeet and 1 Weed. Legacy weed scores ranged from 0.779 to 0.875 on beet targets and 0.742 to 0.917 on weed targets. All proposals exceeded 0.740. The original unscaled model had 94 weed examples versus 17 beets. No reversed labels were found. The current model changes training coverage, scaling and features together. Their individual effects have not been isolated.

Run scripts/groups.ps1 before pilot.py pilot. Run scripts/evaluate.py afterwards. The [frozen parent split](split.json) separates photo IDs. All 72 JPEG hashes were distinct. Possible physical overlap, shared acquisition run and site prevent independent field claims.

| Photo group | Patches | Beet matches / labels | Weed matches / labels | Predicted beet / weed |
|---|---:|---:|---:|---:|
| Training | 32 | 12 / 91 | 79 / 206 | 55 / 207 |
| Development | 20 | 21 / 129 | 25 / 70 | 94 / 94 |
| Reserved G0022428 | 20 | 15 / 111 | 80 / 104 | 28 / 190 |

The initial study used run 1bc5cbf8907a431b8603ee4c5f6b864e. Palette replay 256dad9bd3354c9d817129a719d46970 produced 19 beet and 113 weed candidates on the 12 displayed patches. Same matching rule as below. The reserved parent is now observed and must not become a tuning target. No final independent evaluation has occurred.

## Historical evidence follows

# AgriSense 0.1.3 validation

**Development imagery only. The packaged baseline classified every candidate as weed.** Do not use its class assignments for scouting, plant counts or treatment.

Windows 10.0.26300 x64, Intel family 6 model 154, PowerShell 7.7.0, embedded CPython 3.11.9, Pillow 11.3.0 and Qt for Python 6.8.3. CPU training only. Qt reported a graphics context fallback during capture. Rendered screenshots were inspected.

## Reproduce

Run the [quickstart](../README.md) from the project directory. With the environment bootstrapped, run

```powershell
$python = '.\.local\envs\geoai\python.exe'
& $python scripts/verify.py
& $python scripts/compare.py
& $python scripts/reviews_check.py
& $python -X utf8 scripts/ui_check.py System Dark
& $python -X utf8 scripts/ui_check.py Dark Light
& $python -X utf8 scripts/ui_check.py Light System
```

Close the desktop before UI tests. The example assumes the saved theme starts at System. The final command restores System. The review check replays an existing provider finding in isolated test storage, including a duplicate stale edit. It does not create expert evidence.

## What ran

Source run 03483ef688724e33a3dab4628dfd817c and installed replay b51650f513ac44b48938dc0bc1dacb5e produced the same image_detections.csv SHA-256, aca07638f26250371a001910032419662d612ac910769718df45a4da2370b277. PowerShell independently reopened 132 CSV rows. The source contains 12 patches and 111 labeled boxes in a single development group. There are no tuning, calibration or test groups. Training loss before updates 1 and 40 was 0.700307 and 0.421519. The next update after checkpoint reload matched exactly.

### One-to-one training-image comparison

For each patch and class, process predictions in descending confidence order. Match the unused same-class annotation with greatest box intersection over union if at least 0.50. All boxes use pixel edges. Unmatched candidates may include unannotated plants. No unseen-region accuracy or confidence interval is available.

| Variant | Steps | Beet candidates | Beet matches / 17 | Weed candidates | Weed matches / 94 |
|---|---:|---:|---:|---:|---:|
| Packaged | 40 | 0 | 0 | 132 | 56 |
| Beet weight 6 | 40 | 108 | 5 | 24 | 18 |
| Beet weight 6 | 100 | 95 | 5 | 37 | 26 |
| Beet weight 6 | 200 | 89 | 5 | 43 | 30 |
| Beet weight 6 | 400 | 87 | 4 | 45 | 30 |

The exploratory weighting repeats the contribution of each beet label six times without introducing new imagery. It trades weed matches for beet matches. No variant has been promoted. Independent farms and adjudication are required.

### Test excerpts

```text
12 patches, 111 labels, 1 group, output digests PASS
Review round trip G0022035_b_0_0 0 Weed
["System","Dark","G0022035_b_0_1",2,true]
["Dark","Light","G0022035_b_0_1",2,true]
["Light","System","G0022035_b_0_1",2,true]
```

The final two fields indicate the Baseline tab and absence of horizontal overflow at 360 logical pixels. Desktop capture and installation succeeded on the development host. Clean-account testing remains open. See [acceptance ledger](acceptance.md), [data card](DATA_CARD.md), [model card](MODEL_CARD.md) and [release checksums](RELEASE.md).
The saved web page also passed scripts/browser_check.py in a private Qt browser at 200% zoom. The checks covered theme reload, missing storage, the chosen color scheme, horizontal fit, annotation count and hidden desktop controls.
## 0.1.6 additional parent evaluation

Frozen 0.1.5 weights, three previously unseen parent IDs, one-to-one matches at intersection over union 0.50. AP uses 101 recall levels and ten overlap thresholds from 0.50 to 0.95. Each row is a parent-specific diagnostic, not a separate farm.

| Parent | Beet matches / labels | Weed matches / labels | Beet AP | Weed AP |
|---|---|---|---|---|
| G0022111 | 27/94 | 37/94 | 0.0880 | 0.0415 |
| G0022239 | 33/112 | 59/107 | 0.0758 | 0.1441 |
| G0022373 | 11/87 | 39/110 | 0.0215 | 0.0377 |

No duplicated patch hashes were found. Physical overlap and acquisition independence remain unverified. Run scripts/groups.ps1 and scripts/evaluate.py to reproduce.

### Reproduce the 0.1.6 evaluation

From the project directory after bootstrap, run `& .\.local\envs\geoai\python.exe scripts/evaluate.py --run f0edc1b3a1ef4f99bfe290a0d148965f`. Use your own completed run ID when replaying from a fresh project. The evaluator verifies the checkpoint against its manifest and checks that no parent appears in two groups. It reports patch-level mean absolute count error and bias in counts per 1280 × 1280 image. Overlap and annotation completeness limit interpretation. [Machine-readable results](parent-results.json)
