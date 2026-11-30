#!/usr/bin/env bash
# Operation Nightfall — integration connectivity checks from the Kali player VM.
# Usage: bash ./scripts/nightfall-validation.sh <UBUNTU_HOST_ONLY_IP>

set -u

TARGET="${1:-${NIGHTFALL_TARGET:-}}"

if [[ -z "$TARGET" ]]; then
    echo "Usage: $0 <UBUNTU_HOST_ONLY_IP>" >&2
    exit 2
fi
PASS=0
FAIL=0

if ! command -v curl >/dev/null 2>&1 || ! command -v nc >/dev/null 2>&1 || ! command -v ip >/dev/null 2>&1; then
  echo "Required commands: curl, nc, ip" >&2
  exit 2
fi

echo "======================================"
echo "   OPERATION NIGHTFALL VALIDATION"
echo "======================================"
echo "Target: $TARGET"
echo

check_http() {
  local name="$1" url="$2" code
  code="$(curl --noproxy '*' -L -s --max-time 5 -o /dev/null -w '%{http_code}' "$url" || true)"
  if [[ "$code" == "200" ]]; then
    echo "[PASS] $name - HTTP $code"
    PASS=$((PASS + 1))
  else
    echo "[FAIL] $name - HTTP ${code:-000}"
    FAIL=$((FAIL + 1))
  fi
}

check_port() {
  local name="$1" port="$2"
  if nc -z -w 3 "$TARGET" "$port" 2>/dev/null; then
    echo "[PASS] $name - Port $port open"
    PASS=$((PASS + 1))
  else
    echo "[FAIL] $name - Port $port closed"
    FAIL=$((FAIL + 1))
  fi
}

echo "--- Service Availability ---"
check_http "CTFd Platform" "http://$TARGET:8000/challenges"
check_http "Stage 1 - OSINT" "http://$TARGET:8001/"
check_http "Stage 4 - Web" "http://$TARGET:8004/"
check_http "Stage 5 - Forensics" "http://$TARGET:8005/access.log"
check_port "Stage 6 - SSH" 2222

echo
echo "--- Kali Network Check ---"
if ip -4 route show default | grep -q .; then
  echo "[WARN] Kali has a default IPv4 route (review VirtualBox adapters)"
  FAIL=$((FAIL + 1))
else
  echo "[PASS] No default IPv4 route"
  PASS=$((PASS + 1))
fi

echo
echo "======================================"
echo "RESULTS: $PASS passed, $FAIL failed"
echo "======================================"

if (( FAIL == 0 )); then
  echo "Connectivity checks successful. This is not a full security or solvability test."
  exit 0
fi

echo "One or more checks failed."
exit 1
