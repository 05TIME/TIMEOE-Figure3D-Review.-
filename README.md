# TIMEŒ Figure 3D Independent Reviewer Package

Public materials for a neutral, independent pixel-coordinate transcription exercise based on Figure 3D of Hakonen et al., “Dynamical Casimir effect in a Josephson metamaterial” (PNAS, 2013).

Paper: https://doi.org/10.1073/pnas.1212705110

## Review status and scientific safeguards

The exercise seeks two independent human transcriptions. No manual reviewer digitizations or validated scientific conclusions are included in this publication.

The article body and Figure 3 caption leave a provenance ambiguity concerning panel-D curves. Accordingly, this package uses neutral trace identifiers, `black_solid` and `red_dashed`, and keeps `series_role=unresolved`. Do not infer measured-versus-theoretical identity from line style, color, or curve shape.

## Files

- `figure3d_panelD_crop.png` — source figure crop.
- `figure3d_crop_manifest.md` — source page, crop geometry, calibration and SHA-256 provenance.
- `figure3d_independent_review_protocol.md` — reviewer procedure and governance.
- `figure3d_reviewer_onboarding.md` — onboarding brief.
- `figure3d_digitization_template.csv` — blank submission template.
- `figure3d_intake.py` — CSV schema/governance validator.
- `figure3d_interreview.py` — agreement diagnostics for two frozen independent submissions.

## Reviewer workflow

1. Read the onboarding brief and protocol.
2. Verify the crop against its SHA-256 manifest.
3. Two reviewers work independently using the same pre-agreed x-sampling grid.
4. Freeze reviewer A's submission before reviewer B sees A's coordinates.
5. Preserve both originals; compare only after both are frozen.
6. Keep adjudication separate and document unresolved points.

Trace visible centerlines, not every pixel or raster-mask fragment. Do not bridge occlusions, crossings, or ambiguous overlaps by guess. Record pixel-center coordinates, positive 1σ pixel uncertainties, and explanatory flags. Use printed axis labels only.

## Provenance

- Crop dimensions: 570 × 500 pixels.
- Crop SHA-256: `1f01f3069591442f22726ef07e7b284b65ea94f2921890f4c0124f4d6c0f09ad`
- Source PDF SHA-256: `1da35202d5b2f867a0583869f843d7b421ffbae2de6062fe295d931beeb0ddf4`
- Source: PDF page index 3 (fourth page; printed page 4 of 5).
- Calibration frame: x pixels 15–503 map to −400…+400 MHz; y pixels 19–382 map to n=4…0.

The validator checks schema and governance, not scientific correctness. The comparison utility reports agreement diagnostics; it does not resolve physical interpretation or provenance. Do not commit reviewer submissions to this public repository; return them through the agreed private channel.
