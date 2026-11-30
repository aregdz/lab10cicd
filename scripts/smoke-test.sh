#!/usr/bin/env bash
set -euo pipefail
URL="${1:-http://127.0.0.1:18080}"
echo "Smoke test URL: ${URL}/health"
for i in $(seq 1 30); do
  if curl --fail --silent --show-error "${URL}/health" > /tmp/lab10-health.json 2>/dev/null; then
    cat /tmp/lab10-health.json
    echo
    python3 - <<'PY'
import json
with open("/tmp/lab10-health.json", encoding="utf-8") as f:
    result = json.load(f)
assert result["status"] == "ok"
assert result["environment"] == "test"
print("SMOKE TEST PASSED: /health returned status=ok, environment=test")
PY
    curl --fail --silent --show-error "${URL}/" > /tmp/lab10-home.json
    cat /tmp/lab10-home.json
    echo
    echo "SMOKE TEST PASSED: homepage is available"
    exit 0
  fi
  sleep 2
done
echo "SMOKE TEST FAILED: /health not ready"
exit 1
