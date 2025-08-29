# GDPR Compliance Pack (Default)

This pack is enabled by default via the gateway `values.yaml`:
- `redaction.enabled: true`
- `redaction.policy: gdpr-strict`
- `audit.level: metadata`

Operational guidance:
1. **Data Minimization** — request/response bodies are not logged; only metadata is kept.
2. **Right to Erasure** — delete per-tenant logs on request; see `logging.retentionDays` (default 30).
3. **Access Controls** — use OIDC groups to scope API keys and quotas by tenant.
4. **Data in Transit** — terminate TLS at the ingress with mTLS to the gateway (configure your certs).
5. **Data at Rest** — keep model cache on encrypted volumes where applicable.
