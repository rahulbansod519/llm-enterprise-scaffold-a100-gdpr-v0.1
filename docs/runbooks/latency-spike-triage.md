# Runbook: Latency Spike Triage

1. Check dashboard: P95 latency and queue depth.
2. Verify GPU utilization and VRAM headroom.
3. If queue depth is rising, scale replicas or reduce maxBatchTokens.
4. Inspect gateway logs for 429s and backpressure.
5. Confirm model cache hit ratio.
