# AgriSense 0.1.5 data extension

Additional Paimio part 1 byte ranges from the same CC BY 4.0 source provide 20 labeled patches each for G0022153 (train), G0022285 (development until 0.1.7, training from 0.1.8) and G0022428 (held-out parent). The original 12 visible patches remain in training. Use [groups.ps1](../scripts/groups.ps1) to check the range hashes. The camera, physical overlap and acquisition timestamps remain unresolved.

## Original sample

# AgriSense data card

Victor Bloch, [PaimioSB2023](https://zenodo.org/records/10716274), record 10716274, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The pilot processes cropped RGB images and draws annotations. The author has not endorsed this application.

Paimio, Finland, 2023. The crop stem identifies parent G0022035. Exact time, camera, field ID, crop offsets, ground sampling distance, orientation in map space and physical overlap are unresolved. No GPS or ground area was inferred. All 12 patches belong to a single development group. The 17 beet and 94 weed annotations are box records. They cannot establish unique plant totals.

The label archive MD5 is 8be65405e3e29420f1b16044389bab33. The image archive is only partially fetched. Member CRC and project slice hashes establish repeatability, with no whole-image-archive checksum claim. File ranges and exact SHA-256 values are in [fetch.ps1](../scripts/fetch.ps1). The source class list is SugarBeet followed by Weed. Missing annotations are unknown. Label overlays use the original pixel grid without map reprojection.

2026-12-22. Added three evaluation-only photo groups G0022111, G0022239 and G0022373 from the same Victor Bloch PaimioSB2023 CC BY 4.0 record. No training or threshold changes. See scripts/groups.ps1 for byte ranges and local SHA-256 hashes.
