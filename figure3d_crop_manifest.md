# Figure 3D source-render and crop manifest

## Immutable source
- Article DOI: https://doi.org/10.1073/pnas.1212705110
- Source PDF SHA-256: `1da35202d5b2f867a0583869f843d7b421ffbae2de6062fe295d931beeb0ddf4`
- PDF page index: 3 (fourth page; printed page 4 of 5)
- Renderer: PyMuPDF / fitz, 4 × 4 render matrix (288 dpi)
- Full rendered page: 2340 × 3132 px
- Crop rectangle (left, top, right, bottom): `(1279, 2160, 1849, 2660)`

## Reproducible crop
- Crop size: 570 × 500 px, RGB
- Crop PNG SHA-256: `1f01f3069591442f22726ef07e7b284b65ea94f2921890f4c0124f4d6c0f09ad`
- Includes panel D, inset, axes, and detuning labels.
- Calibration frame: x=15..503 maps to −400..+400 MHz; y=19..382 maps to n=4..0. Verify calibration against source crop before reporting calibrated values.

## Interpretation safeguards
The article body and Figure 3 caption leave a provenance ambiguity for panel-D curves. Keep `black_solid` and `red_dashed` as neutral style identifiers and `series_role=unresolved` until authoritative clarification. No coordinates are supplied; the crop checksum does not validate any manually selected point.
