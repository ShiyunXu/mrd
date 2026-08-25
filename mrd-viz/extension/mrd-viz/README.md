# MRD Viz

A Visual Studio Code extension for inspecting [MRD](https://github.com/ismrmrd/mrd) (Magnetic Resonance Data) files directly in the editor. Open a `.mrd` file to view a thumbnail mosaic of its images alongside acquisition, waveform, and header metadata.

## Features

- Opens `.mrd` files in a custom editor (thumbnail mosaic + metadata panels).
- Select a tile to load its full-resolution image on demand.
- Browse image, acquisition, waveform, and raw-stream metadata, including a raw JSON view.
- Start the D3 comparison scaffold by selecting multiple `.mrd` files and opening the new compare view.

## Quick start for researchers

The intended install path is a packaged VSIX from a GitHub Release. The extension now bundles its own backend, so there is no Python/PyPI setup step for the default flow:

1. Open the stable release page: https://github.com/ShiyunXu/mrd/releases/tag/mrd-viz-v0.1.0
2. Download the latest `mrd-viz-*.vsix` from the MRD Viz GitHub Release assets.
3. Install it with `code --install-extension mrd-viz-*.vsix`.
3. Open a local `.mrd` file (or run `MRD Viz: Open File`) to view it in a regular VS Code window.

If you are working from a local checkout, the extension can still fall back to `mrdViz.pythonPath`, a managed virtual environment, or a development `.venv` when a bundled backend is not present.

See [mrd-viz/docs/RESEARCHER_ONBOARDING_AND_ROADMAP.md](../../docs/RESEARCHER_ONBOARDING_AND_ROADMAP.md) for the phased roadmap and the broader functionality plan.

## Requirements

MRD Viz relies on a Python backend (the `mrd_viz` package) to read `.mrd` files. You need:

- Python 3.12
- The `mrd_viz` backend installed into an environment the extension can find.

Point the extension at the interpreter with the `mrdViz.pythonPath` setting (see below). During local development the extension also auto-detects a virtual environment at `mrd-viz/backend/.venv`.

## Extension Settings

This extension contributes the following settings:

- `mrdViz.pythonPath`: Python executable used to run `python -m mrd_viz.cli`. Set this to the backend environment's interpreter.
- `mrdViz.maxThumbnails`: Maximum number of image thumbnails requested for the initial view (default `128`).
- `mrdViz.backendTimeoutMs`: Timeout in milliseconds for a single backend process (default `30000`).

## Commands

- `MRD Viz: Open File` — open the selected or picked `.mrd` file in MRD Viz.

## Known Issues

- Non-`.mrd` files and non-`file://` resources are rejected with a warning; only local `.mrd` files are supported.

## Release Notes

### 0.1.0

Bundled-backend release: install the VSIX from a GitHub Release and open `.mrd` files without installing Python or the backend separately. Includes the custom editor, thumbnail mosaic, on-demand full-resolution images, and metadata panels.
