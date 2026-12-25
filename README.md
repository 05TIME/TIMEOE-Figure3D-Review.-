# TIMEŒ Figure 3D Independent Reviewer Package

Public materials for a neutral, independent pixel-coordinate transcription exercise based on Figure 3D of Hakonen et al., “Dynamical Casimir effect in a Josephson metamaterial” (PNAS, 2013).

Paper: https://doi.org/10.1073/pnas.1212705110

## Review status — source image replacement pending

**Reviewer hold:** Do not begin digitization from the currently listed crop. The project owner has designated a newly supplied JPEG as the replacement source, but its binary has not yet been published to this repository. The existing PNG and its checksum remain in the repository only as legacy files and are not the approved replacement.

The intended replacement image is `figure3d_panelD_crop.jpeg` (320 × 320 px, RGB), SHA-256:
`65935de6eae1b4d9851b1f45c047563e28c26555a16c154ff31ad5dda2ca8630`.

See `REPLACEMENT_IMAGE_STATUS.md` for the transfer and release gate. Do not treat the JPEG as repository-published or verified until its bytes are present in `main` and the checksum is independently rechecked.

## Scientific safeguards

The exercise seeks two independent human transcriptions. No manual reviewer digitizations or validated scientific conclusions are included in this publication.

The article body and Figure 3 caption leave a provenance ambiguity concerning panel-D curves. Accordingly, this package uses neutral trace identifiers, `black_solid` and `red_dashed`, and keeps `series_role=unresolved`. Do not infer measured-versus-theoretical identity from line style, color, or curve shape.

## Files

- `figure3d_panelD_crop.jpeg` — intended replacement source image; pending binary publication.
- `figure3d_panelD_crop.png` — legacy crop; not approved for new reviewer work.
- `figure3d_crop_manifest.md` — legacy source-render/crop provenance; must be revised for the JPEG before release.
- `figure3d_independent_review_protocol.md` — reviewer procedure and governance.
- `figure3d_reviewer_onboarding.md` — onboarding brief.
- `figure3d_digitization_template.csv` — blank submission template.
- `figure3d_intake.py` — CSV schema/governance validator.
- `figure3d_interreview.py` — agreement diagnostics for two frozen independent submissions.

## Reviewer workflow

1. Wait for the replacement-image release notice.
2. Verify the released JPEG against its SHA-256 manifest.
3. Two reviewers work independently using the same pre-agreed x-sampling grid.
4. Freeze reviewer A's submission before reviewer B sees A's coordinates.
5. Preserve both originals; compare only after both are frozen.
6. Keep adjudication separate and document unresolved points.

Trace visible centerlines, not every pixel or raster-mask fragment. Do not bridge occlusions, crossings, or ambiguous overlaps by guess. Record pixel-center coordinates, positive 1σ pixel uncertainties, and explanatory flags. Use printed axis labels only.

The validator checks schema and governance, not scientific correctness. The comparison utility reports agreement diagnostics; it does not resolve physical interpretation or provenance. Do not commit reviewer submissions to this public repository; return them through the agreed private channel.
