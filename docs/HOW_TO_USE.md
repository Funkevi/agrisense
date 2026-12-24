# How to use AgriSense

This Windows x64 preview answers one question. Which green patches deserve a second look? It works offline with one displayed sugar beet photo and two more training photos. The 12 patches may overlap.

## 1. Open a real sample

Use the project folder on D: with Windows PowerShell 5.1 or PowerShell 7. Keep 4 GiB free for installation and rollback. Windows needs .NET Framework 4.8 and the Qt runtime prerequisites. The local build includes Python and Qt. No GPU or server is required.

For the local installer, keep AgriVisionAI-Setup-x64.exe beside AgriSense-0.1.8.zip in dist/windows. Check SHA256SUMS.txt and follow your organization's policy for unsigned software. Setup extracts into installed and refuses an existing installation. For portable use, keep the complete extracted directory together inside this project. Run AgriVisionAI.exe in installed or dist/windows/AgriVisionAI. The original filenames preserve automation compatibility.

In the prepared workspace the latest run opens automatically. A new workspace needs data and a run first. There is no separate project wizard. From the project root use

```powershell
. .\scripts\bootstrap.ps1
.\scripts\fetch.ps1
.\scripts\groups.ps1
Start-Process .\installed\AgriVisionAI.exe -ArgumentList '--pilot' -Wait
.\installed\AgriVisionAI.exe
```

For portable processing substitute dist\windows\AgriVisionAI for installed. The pilot writes a new runs subfolder. Wait for it to finish before opening the viewer. Processing has no cancel button. If interrupted, rerun the command. Completed runs stay available. Downloads resume at the last verified file.

**Source** · Victor Bloch, [Zenodo 10716274](https://zenodo.org/records/10716274), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The 2023 collection has no confirmed capture day for this parent. The script expects PaimioSB2023_labels.zip (8,826,053 bytes) and 5,194,304 bytes from PaimioSB2023_images_part1.zip (1,977,317,156 bytes total). The script checks SHA-256 for each slice. Inputs are 1280 × 1280 RGB JPEGs paired by stem with text rows of class, normalized center x and y, width and height. Arbitrary photos are unsupported.

![1. Original sugar beet patch in the light viewer](images/input.png)

**1** · Select G0022035_b_0_0 and choose **Photo**. Use the arrows to move between patches.

## 2. Compare evidence

![2. Provider annotations in the light viewer](images/overview.png)

**2** · Choose **Labels**. The first patch has 14 annotations. B means sugar beet and W means weed. Unmarked ground has no confirmed class.

![3. Classifier candidates in the dark viewer](images/results.png)

**3** · Choose **Baseline**. Compare the locations and sizes of the 15 candidates with the labels. Totals can hide missed plants and extra boxes. These results come from training imagery. Under **Theme**, choose **Light**, **Dark** or **System**. The desktop saves this setting locally.

## 3. Save a review

On desktop, use **Review label**, match the numbered box on the photo to the entry in the dialog, then choose **Sugar beet**, **Weed** or **Uncertain**. Confirm only a finding you can support. Cancel leaves the original untouched. **History** shows the last 20 revisions. **Undo review** withdraws the latest active review and keeps its history. Original labels stay visible. **Export reviews** writes saved history to a new runtime subfolder as expert_reviews.csv. A saved review is required. Reviewers must establish expertise separately. No expert corrections are supplied.

Each completed run includes image_detections.csv with pixel-edge coordinates and uncalibrated weed scores. The read-only browser equivalent is index.html beside the patch images. Keep the folder intact. Browser storage may be unavailable for local files. Use the desktop for persistent reviews.

![4. Narrow photo view](images/mobile.png)

**4** · On narrow screens scroll below the photo for controls. **Help and exports** explains the workflow. **Why is field mode unavailable?** explains the missing field evidence. Coordinates, ground scale and verified coverage are required for hectares. Routes also require field boundaries, access permissions, gates and paths.

## Recovery

- Empty or incompatible inputs — verify the four source files with scripts/fetch.ps1 and rerun the pilot. Do not substitute another archive or change hashes.
- Offline — existing runs work locally. Initial download needs Zenodo. No model pack is required for viewing. Processing trains a small classifier from scratch.
- Low memory or disk space — close other heavy jobs and retry when resources are available. Never redirect working files to another drive.
- Write failure — check the project path, available space and permissions. Close other copies before retrying.
- Back up data, runtime and runs together with the viewer closed inside this project on D:. Restore a copy and verify the manifest before reopening. For an update retain the old installed folder under a new backup name first. Uninstall by removing only the installed program folder after backup. No registry uninstaller or automatic migration is provided.


**Known issue** — The updated classifier remains experimental. Use Labels when checking provider classes. See [validation](VALIDATION.md).
Version 0.1.8 also needs scripts/groups.ps1 for the extra Paimio image slices. The displayed photo remains G0022035. The detector trains on 496 provider boxes from three source photos. On four other photos it found 147 of 404 beets and 301 of 415 weeds. On G0022428 it found none of the 111 beets. Use the predictions for comparison only.
