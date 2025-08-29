# Architecture Overview

- **llm-gateway**: OpenAI-compatible API, auth, quotas, audit, routing.
- **vllm-server**: High-throughput LLM inference.
- **telemetry**: Metrics, dashboards, alerts.
- **operator**: (Planned) CRDs to declaratively manage deployments.
- **security**: SBOMs, signatures, admission policies.
