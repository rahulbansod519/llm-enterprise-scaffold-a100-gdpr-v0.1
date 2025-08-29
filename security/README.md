# Security & Compliance

- Generate SBOMs (CycloneDX) for each image in CI.
- Sign images using `cosign` and produce SLSA provenance attestations.
- Admission policies (Kyverno/OPA) to only admit signed images.
- Example policies in `policies/`.
