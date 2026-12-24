# AgriSense 0.1.8 · 2026-12-25

| ID | Requirement | Check | Observed | Evidence | Status |
|---|---|---|---|---|---|
| G4 | New plant detector scored once on reserved photos | scripts/evaluate.py | 147/404 beet and 301/415 weed matches at IoU 0.50. Version 0.1.7 found 86 and 215 | [Validation](VALIDATION.md) | verified |
| G4 | Beets found on every reserved photo | scripts/evaluate.py | 0 of 111 beets found on G0022428. Not tuned further because those photos are reserved | [Model card](MODEL_CARD.md) | failed |

# AgriSense 0.1.6 · 2026-12-22

| ID | Requirement | Check | Observed | Evidence | Status |
|---|---|---|---|---|---|
| G1/G2 | Additional labeled parent photos | groups.ps1 and evaluate.py | Three additional 20-patch parents verified by range SHA-256 and member CRC. 132 distinct image hashes across seven parents | [Parent results](parent-results.json) | verified |
| G3/G4 | Frozen model evaluation | evaluate.py --run f0edc1b3a1ef4f99bfe290a0d148965f | 71/293 beet and 135/311 weed matches across three new parents. Class AP and count errors reported per photo | [Validation](VALIDATION.md) | verified |
| G2/G5/G8 | Independent validation, hectares and routing | Metadata and inputs audit | Need verified field/run identities, spatial overlap and scale data, permitted paths, gates, inspected controls and observed effort | [Data card](DATA_CARD.md) | blocked |
| G6 | Review and export | dialog_check.py and reviews_check.py | Escape without save, confirm provider finding, undo, export, and conflict replay passed in isolated storage | [Guide](HOW_TO_USE.md) | verified |
| G7 | Package and replay | Setup, EXE --pilot and --capture, verify.py | Installed on development host. Saved detections hash reproduced and screenshots captured | [Release](RELEASE.md) | verified |
| G7 | Portable and setup guards | Relocated ZIP launch and setup with occupied target or invalid ZIP | Launch successful at a path with spaces. Setup rejected both cases | [Release](RELEASE.md) | verified |
| G7 | Release qualification | Separate clean Windows account and deployment checklist | No clean-host run, signing or redistribution clearance. Updates and uninstall remain manual | [Release](RELEASE.md) | pending |

## Earlier checks

# AgriSense 0.1.5 · 2026-12-22

| ID | Requirement | Check | Expected | Observed | Evidence | Version | Status |
|---|---|---|---|---|---|---|---|
| G1 | Data extension | groups.ps1 | Three valid ranges | SHA-256 and member CRC passed | DATA_CARD.md | 0.1.5 | verified |
| G2 | Parent isolation | evaluate.py | No repeated JPEG hash | 72 images, four distinct parent IDs | split.json | 0.1.5 | verified |
| G2 | Independent farms | Metadata audit | Verified location and run | No confirmed geography or overlap. Retry with provider metadata | DATA_CARD.md | 0.1.5 | blocked |
| G3/G4 AgriVision-03 | Both class matches | evaluate.py | Both classes found | Held-out photo 15/111 beet and 80/104 weed. No accuracy gate passed | VALIDATION.md | 0.1.5 | verified |
| G6 | Palette | Capture and contrast calculation | Blue, orange and white, original RGB intact | Primary text 6.44 and 9.64, orange with navy 8.09, focus 4.86 and 6.57 | images/ | 0.1.5 | verified |
| G7 | Windows host | Setup, pilot, capture, verify.py | Successful replay | Three exit codes 0 and hashes verified | RELEASE.md | 0.1.5 | verified |

Remaining field, release and UI checks listed below stay open. The previous model failure is retained for comparison.

## Historical ledger

# AgriSense acceptance ledger

All rows apply to 0.1.3. Commands use the project root after bootstrap. Python commands use the embedded interpreter as in [validation](VALIDATION.md).

| ID | Requirement | Command or check | Expected | Observed | Artifact | Version | Status |
|---|---|---|---|---|---|---|---|
| G0 | Project isolation | bootstrap.ps1 and verify.py | Reject external paths | Drive, traversal, UNC and stream rejected. 3.89 GiB project at check | reports/doctor.txt | 0.1.3 | verified |
| G1 / AgriVision-01 | Real image pairing | fetch.ps1 and pilot.py inspect | Check source and render | Label MD5, image member CRC and hashes. 12 pairs, visual spot check | reports/preview.jpg | 0.1.3 | verified |
| G2 / AgriVision-02 | Independent preparation | verify.py | No spatial leakage | One group. Camera, crop offsets and overlaps unresolved | catalog.sqlite | 0.1.3 | blocked |
| AgriVision-02 | Pixel geometry | verify.py | Valid positive boxes, empty unknown | 111 boxes. No automatic negatives | DATA_CARD.md | 0.1.3 | verified |
| G3 / AgriVision-03 | Numeric first result | pilot.py pilot and Import-Csv | Stable pixel output | 132 candidates, identical replay | image_detections.csv | 0.1.3 | verified |
| G4 | CPU update and reload | pilot.py pilot | Same next update | Exact repeat, no independent validation | smoke.json | 0.1.3 | verified |
| G4 / AgriVision-03 | Both classes detected | compare.py | Both classes present | All baseline predictions weed. Weighted study inconclusive | VALIDATION.md | 0.1.3 | failed |
| AgriVision-03 | Multispectral masks | Inspect inputs | Verified bands and year | No authorized RGB plus NIR set | DATA_CARD.md | 0.1.3 | blocked |
| G5 / AgriVision-04 | Hectares and decision study | Inspect coverage | Verified scale, independent observations, access graph | No field, gate, path, survey or time log | DATA_CARD.md | 0.1.3 | blocked |
| AgriVision-05 | Preserve conflict | reviews_check.py | Two revisions retained | One stale revision tagged, reopened and exported | scripts/reviews_check.py | 0.1.3 | verified |
| AgriVision-05 | Access, infeasibility, future data, effort | Inspect field inputs | Reviewed routes, forecasts and times | No eligible evidence. No advice shown | HOW_TO_USE.md | 0.1.3 | blocked |
| G6 | Theme and layout | ui_check.py and EXE --capture | Saved choice, same tab and patch | Three launches and 360 px passed | images/ | 0.1.3 | verified |
| G6 | Saved HTML | browser_check.py | Reload, storage denied, 200% zoom | Seven checks passed in a private Qt browser | scripts/browser_check.py | 0.1.3 | verified |
| G6 | Full UI matrix | Manual tests | Live OS switch, keyboard, long paths, cancellation, editor undo and recovery | Live theme, keyboard, long path, cancelled training, undo, conflict, locked storage and missing photo passed | scripts/matrix.py, scripts/scheme_check.py, scripts/recovery_check.py, scripts/lifecycle.py | 0.1.8 | verified |
| G7 | Development host package | Setup --test, EXE --pilot and --capture | Valid package, renders | Exit codes 0, hashes match, unsigned | RELEASE.md | 0.1.3 | verified |
| G7 | Release qualification | Clean Windows account | Install, offline, rollback and uninstall | No separate clean host or signing certificate | RELEASE.md | 0.1.3 | pending |
| G8 | Operational approval | Independent field study | Approved tolerances and review | No final farms or reviewer | VALIDATION.md | 0.1.3 | blocked |
| AgriVision-06 | Output contracts | Inspect schemas | Units and prerequisites | See below | acceptance.md | 0.1.3 | verified |

## Named outputs

| File | Stable keys, fields and units | Input and check | Availability |
|---|---|---|---|
| image_detections.csv | id, image, parent, x1_px, y1_px, x2_px, y2_px, prediction, weed_score, split | Paired RGB, ordered edges in [0,1280], score in [0,1] | Local run |
| field_anomalies.gpkg | field_id, anomaly_id, class, geometry, affected_ha | Projected masks, dissolve total overlap | Blocked by missing georeferencing and masks |
| valid_area.csv | field_id, acquired_at, valid_ha, unknown_ha | Verified extent, coverage and square metres divided by 10000 | Blocked by scale and boundaries |
| scouting_plan.gpkg | visit_id, field_id, gate_id, sequence, geometry, visit_cost_min | Permitted path and return budget, reserve controls | Blocked by access and walking observations |
| expert_reviews.csv | id, image, label_index, base, revision, finding, time_utc, conflict | Saved finding, revision and UTC time | On demand, no real expert review supplied |
| learning_curve.csv | run_id, policy, reviewed_count, metric, value | Common inspected pool and held-out farms | Blocked by missing review series |

0.1.6 additional host test — Both backup and current build launched, with review database and theme hashes preserved after opening the backup. Full clean-host rollback remains pending.
