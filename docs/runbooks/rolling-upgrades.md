# Runbook: Rolling Upgrades

1. Drain one replica.
2. Deploy new image tag to canary (10% traffic).
3. Verify SLOs for 15 minutes.
4. Roll out to remaining replicas.
5. If errors > SLO, rollback immediately.
