# Incoming image triage — 2026-12-25

## Decision
The newly supplied JPEG is **not accepted as a replacement** for the Figure 3D source crop in this repository. The existing 570 × 500 px source crop remains the immutable review baseline.

## Incoming asset
- Local filename at intake: `7021F3D7-7D50-413E-B798-4196D3BE0CF6.jpeg`
- Dimensions: 320 × 320 px
- SHA-256: `65935de6eae1b4d9851b1f45c047563e28c26555a16c154ff31ad5dda2ca8630`
- Visual features: horizontal axis labeled Frequency (MHz), visible ticks around 580–640 MHz, and three curves (blue dash-dot, black solid, red dashed). The visible legend is clipped/truncated.

## Comparison with the registered Figure 3D crop
The registered crop is 570 × 500 px and depicts three detuning profiles against ν (MHz), with a visible range approximately −400 to +400 MHz, vertical scale n=0 to 4, detuning annotations (Δ=165, 192, 245 MHz), and an inset. Its SHA-256 remains:

`1f01f3069591442f22726ef07e7b284b65ea94f2921890f4c0124f4d6c0f09ad`

The incoming JPEG differs in dimensions, axis labeling/range, visible annotations, and plotted structure. It therefore cannot be treated as the same panel or calibrated with the registered crop's pixel-to-axis transform.

## Handling
- Preserve the incoming JPEG separately as an unverified candidate; do not overwrite the registered crop.
- Do not digitize it under the current Figure 3D protocol or mix its coordinates with existing reviewer data.
- To reassess it, first establish its publication/source, figure and panel number, full uncropped image, and original axis/legend labels. Then create a separately versioned source manifest and calibration.
- The existing source crop checksum was rechecked and matches the registered manifest.

## Validation status
- Existing source-crop integrity: PASS.
- Python syntax compilation for `figure3d_intake.py` and `figure3d_interreview.py`: PASS.
- Blank reviewer template: intentionally contains no submissions; the intake validator correctly rejects it as empty. This is not a reviewer-data validation result.
- Independent human reviewer submissions: not yet received.
- Scientific validation and measured/theoretical series attribution: NOT ESTABLISHED.
