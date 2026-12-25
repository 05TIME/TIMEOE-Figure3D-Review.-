# Replacement image status

**Status: blocked pending binary publication.**

The project owner approved replacing the prior PNG crop with the JPEG supplied in chat.

## Intended replacement

- Filename: `figure3d_panelD_crop.jpeg`
- Format: JPEG
- Dimensions: 320 × 320 pixels
- Color mode: RGB
- SHA-256: `65935de6eae1b4d9851b1f45c047563e28c26555a16c154ff31ad5dda2ca8630`

## Repository state at this commit

- The intended JPEG is **not yet present** in the repository.
- The legacy `figure3d_panelD_crop.png` and its old checksum entry remain unchanged.
- The old PNG must not be used for new reviewer digitization.
- The SHA-256 above was computed from the uploaded JPEG in the ChatGPT working session; it has not yet been rechecked against a GitHub-hosted copy.

## Release gate

Before inviting reviewers, publish the exact JPEG bytes at `figure3d_panelD_crop.jpeg`, independently fetch the GitHub copy, verify its SHA-256 equals the value above, update `SHA256SUMS.txt` and `figure3d_crop_manifest.md`, and revise reviewer calibration/onboarding details to match this 320 × 320 image. Do not carry over the legacy PNG crop geometry or calibration without re-deriving them from the replacement image and the authoritative source.
