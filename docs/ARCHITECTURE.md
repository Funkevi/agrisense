# AgriSense architecture

```mermaid
flowchart TD
    Z[Zenodo 10716274] --> F[Fetch verified byte ranges]
    F --> P[Pair RGB patches and labels]
    P --> C[SQLite catalog and label overlays]
    P --> L[Train patch classifier]
    L --> B[Score green regions]
    B --> E[Detection CSV]
    B --> H[Local HTML viewer]
    C --> H
    H --> D[AgriSense desktop]
    D --> R[Review revisions in SQLite]
    R --> X[Review CSV]
```

## Local boundaries

1. [Bootstrap](../scripts/bootstrap.ps1) requires the fixed project directory and checks path components. [Setup](../scripts/setup.ps1) uses [pinned archives](../dependencies.lock.json). [Fetch](../scripts/fetch.ps1) obtains label and image slices. No model download occurs.
2. [Pilot](../src/pilot.py) reads ZIP entries in memory using the central directory and checks member CRCs. It matches G0022035 patches by stem, converts normalized centers to clipped pixel edges and stores the original targets in SQLite. Missing labels contribute no negative examples. Partial runs are excluded from the desktop.
3. Each completed run has images, overlays, a catalog, smoke checkpoint, CSV, HTML and SHA-256 manifest. [Web UI](../web/index.html) uses a canvas and local files only. The classifier scores connected green regions using resized RGB patches and box dimensions. Only the photo viewer runs in an ordinary browser.
4. [Qt shell](../src/view.py) verifies run output hashes, inserts the saved payload into the current UI, and uses a local profile. The desktop appends review revisions outside immutable run folders. A stale base is retained as a conflict. Withdrawal is a separate entry. No automatic review promotion occurs.
5. [Windows launcher](../packaging/windows/App.cs) runs the adjacent embedded interpreter. [Build](../packaging/windows/build.ps1) generates a directory package, portable ZIP and a checksum-bound two-file setup. A mismatched archive or existing installation stops setup. Desktop startup errors currently return exit codes with limited explanation.

## Service boundary

There is no listening API, cloud deployment, external map provider or offline synchronization service. The desktop and browser share the saved run. Location-based operations remain unavailable pending field evidence.

src/scheme.py passes a live Windows light or dark change to the open desktop page. src/detector.py finds and labels plants for new runs. Saved runs keep the results of the version that made them.
