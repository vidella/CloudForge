# First-response runbook

Use this sequence when the demo application appears unavailable. Do not jump straight to restarting everything.

1. Confirm the symptom: `curl -i http://localhost:8000/health`
2. Check container state: `docker compose ps`
3. Inspect recent logs: `docker compose logs --tail=100 app`
4. Inspect health details: `docker inspect cloudforgeapp --format '{{json .State.Health}}'`
5. Check metrics: `curl -s http://localhost:8000/metrics`
6. Check Prometheus targets at `http://localhost:9090/targets`.
7. Check Grafana at `http://localhost:3000`.
8. Record the evidence, likely cause, fix and verification in an incident report.

Only restart a service after collecting enough evidence to explain why.
