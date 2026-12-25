# Figure 3D independent reviewer onboarding brief

## Objective
Two independent reviewers manually trace visible Figure 3D curves from the immutable published crop. This is pixel-coordinate transcription, not physics interpretation or assignment of experimental/theoretical roles.

## Qualifications
- Comfortable reading scientific plots and recording pixel coordinates reproducibly.
- Able to follow a written protocol and report uncertainty.
- No requirement to endorse TIMEŒ or any scientific conclusion.
- Disclose prior involvement with the paper, authors, dataset, or analysis.

## Materials
- `figure3d_panelD_crop.png` (570 × 500 px; SHA-256 `1f01f3069591442f22726ef07e7b284b65ea94f2921890f4c0124f4d6c0f09ad`)
- `figure3d_digitization_template.csv`
- `figure3d_independent_review_protocol.md`
- `figure3d_crop_manifest.md`

## Task
1. Confirm crop checksum and read protocol.
2. Trace visible centerlines using neutral styles `black_solid` and `red_dashed`.
3. Keep `series_role=unresolved`.
4. Record detuning only when directly legible; otherwise flag ambiguity.
5. Record positive one-standard-deviation pixel uncertainties and explain ambiguous/occluded sections.
6. Return a completed CSV with reviewer ID and pass ID. Do not inspect another reviewer's coordinates before freezing your own.

## Independence and handling
Original CSVs will be retained unchanged. Comparison reports agreement diagnostics; it does not average traces or decide correctness. Adjudication is a separately documented derivative.

## Limitations
No curve fitting, interpolation across occlusions, physical-unit interpretation, or experimental/theoretical classification is requested. The article's Results text and Figure 3 caption contain a provenance ambiguity that remains unresolved pending authoritative clarification. Do not use raster color-mask fragments as centerline measurements.

## Suggested contribution terms
Acknowledgement may be offered with the reviewer's permission. No authorship, payment, or institutional endorsement is promised. Agree any compensation or authorship terms separately and in writing before work begins.

## Return checklist
- [ ] Reviewer identity/affiliation and relevant experience supplied voluntarily.
- [ ] Conflict-of-interest statement supplied.
- [ ] Crop checksum confirmed.
- [ ] Completed CSV and notes returned.
- [ ] Reviewer confirms independent completion.
