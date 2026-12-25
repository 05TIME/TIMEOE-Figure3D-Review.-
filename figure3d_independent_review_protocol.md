# Figure 3D independent digitization protocol (pre-registration)

## Purpose and status
This protocol defines how two independent reviewers create candidate pixel-coordinate traces from the immutable 570 × 500 px crop. It does not resolve the article's body/caption inconsistency or authorize measured/theoretical labels. No reviewer data are included.

Source image: `figure3d_panelD_crop.png`  
SHA-256: `1f01f3069591442f22726ef07e7b284b65ea94f2921890f4c0124f4d6c0f09ad`  
Input schema: `figure3d_digitization_template.csv`

## Reviewer independence
1. Assign two distinct human reviewers; one person making two passes is repeatability, not independent review.
2. Both receive the same crop checksum, coordinate convention, calibration, and trace rules.
3. Reviewer A freezes a CSV before Reviewer B sees A's coordinates.
4. Record reviewer/pass ID, trace style, coordinates, uncertainties, and ambiguity flags.
5. Preserve originals unchanged; adjudication is a third derivative with a change log.

## Trace identity and segmentation
- Use neutral styles `black_solid` and `red_dashed`.
- Keep `series_role=unresolved` until authoritative clarification.
- Use printed detuning labels only; do not infer detuning from curve shape.
- Do not infer measured/theoretical identity from color or line style.
- Trace visible centerlines, not every colored pixel or vertical color-mask run.
- Do not bridge occlusions, crossings, or overlaps by guess; flag and note ambiguity.
- Both reviewers use the same pre-agreed x-sampling grid, documented before tracing.

## Pixel coordinates and uncertainty
- Coordinates are pixel centers in the 570 × 500 crop; x increases rightward, y downward.
- Record one centerline estimate per selected x.
- Estimate positive 1σ `pixel_sigma_x` and `pixel_sigma_y`, considering stroke thickness, antialiasing, resolution, and ambiguity.
- Do not substitute raster vertical-run midpoints for centerline estimates.
- Explain flags for occlusion, overlap, low contrast, clipping, uncertain detuning, or other ambiguity.

## Calibration and comparisons
Verify axis ticks, units, and transform against the crop before reporting calibrated values; propagate pixel uncertainties and avoid false precision.
After both files are frozen, compare matching neutral trace IDs and shared x positions; report pointwise y differences, mean/median absolute difference, maximum difference, and uncertainty-normalized residuals. Plot both passes over the crop. Pre-register any acceptance threshold before viewing reviewer B. If disagreement exceeds it, request adjudication or retracing; do not silently average. Retain originals and exclusions.

## Acceptance gates
- [ ] Crop checksum matches.
- [ ] Two distinct reviewers and frozen independent files are documented.
- [ ] Neutral trace and detuning identities are checked against visible labels.
- [ ] Ambiguous regions are flagged, not guessed.
- [ ] Pixel uncertainties are justified and propagated.
- [ ] Agreement is reported with plots and pre-registered criteria.
- [ ] Author clarification or authoritative corrected source resolves the body/caption discrepancy before assigning measured/theoretical roles.
- [ ] Experimental data, theoretical predictions, and digitization candidates remain separate.

## Current limitation
Only a blank template and raster-mask candidate inventory exist; no independent manual digitization has been performed or accepted. Series identity remains unresolved pending authoritative clarification.
