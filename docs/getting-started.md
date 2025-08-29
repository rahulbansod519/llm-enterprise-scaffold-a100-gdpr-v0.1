# Getting Started (15 minutes)

## Prerequisites
- Kubernetes 1.27+ with NVIDIA GPU support (or CPU for testing)
- Helm 3.12+
- (Optional) Prometheus/Grafana admin access

## Steps
```bash
# 1) Install telemetry (optional)
helm install telemetry charts/telemetry

# 2) Install vLLM server
helm install vllm charts/vllm-server -f charts/vllm-server/values.yaml

# 3) Install gateway
helm install gateway charts/llm-gateway -f charts/llm-gateway/values.yaml
```

## Test
```bash
curl -s http://gateway:8080/v1/chat/completions -H "Authorization: Bearer test" -d '{
  "model":"mistral-7b-instruct",
  "messages":[{"role":"user","content":"Hello!"}]
}'
```


---
### GDPR defaults
- Redaction is **ON** by default and audit logs store only metadata.
- Default log retention is **30 days** (change in `charts/llm-gateway/values.yaml`).
- For stricter environments, enable mTLS at ingress and apply Kyverno policies in `security/policies/`.
