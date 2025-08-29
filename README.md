# LLM Serving Enterprise — Repo Scaffold (v0.1)

This is a starter scaffold for an enterprise-grade, OpenAI-compatible LLM serving distribution built on vLLM.

## Quickstart
- `charts/` contains installable Helm charts (`llm-gateway`, `vllm-server`, `telemetry`, etc.).
- `operator/` contains CRDs (YAML) and an example controller skeleton.
- `docs/` includes Getting Started, runbooks, and release processes.
- `distro/` hosts release notes, advisories, and third-party notices.

> NOTE: Models are **BYOW** (bring-your-own-weights). Do not commit weights to the repo.
