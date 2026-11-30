# Testing and validation

## Archived integration validation

The current Kali validation script checks five service endpoints, the Stage 4 dashboard's actual Stage 5 download link, and one basic route condition. The archived results below predate the added dashboard-link check. The archived results recorded:

```text
[PASS] CTFd Platform - HTTP 200
[PASS] Stage 1 - OSINT - HTTP 200
[PASS] Stage 4 - Web - HTTP 200
[PASS] Stage 5 - Forensics - HTTP 200
[PASS] Stage 6 - SSH - Port 2222 open
[PASS] No default IPv4 route

RESULTS: 6 passed, 0 failed
```

These are historical results from the saved project validation run. Re-run the script on the actual target before presenting the environment as currently healthy.

## What the script verifies

- CTFd's challenge page is reachable over HTTP.
- Stage 1, Stage 4 and Stage 5 return HTTP 200.
- The script submits the intended SQL-injection test credentials to the isolated Stage 4 challenge panel, extracts the absolute Stage 5 URL rendered in the dashboard, and checks that URL for HTTP 200. This intentionally exercises the vulnerable CTF route; run the script only against your own isolated lab.
- Stage 6 accepts a TCP connection on port 2222.
- Kali has no default IPv4 route in the tested play configuration.

## What it does not verify

- It does not solve any challenge or validate any submitted flag.
- It does not check that Stage 2 and Stage 3 artifacts are correct.
- It does not test CTFd prerequisite enforcement or attempt all unintended access paths.
- It does not validate a clean reset of the Stage 6 container's writable state.
- It does not prove complete isolation: it does not inspect IPv6 routes, every adapter, firewall rules, or all possible egress paths.

## End-to-end playtest evidence

The Assignment 01 report records a full S1-to-S6 playtest, exact-match flag submissions, prerequisite progression, and a completed scoreboard of 700 points. It also records an isolation check and a Stage 6 reset/recovery demonstration.

For a new run, capture fresh evidence for:

1. Correct flag accepted and score changes.
2. Incorrect flag rejected without points.
3. Later stage blocked until its prerequisite is met.
4. Each stage solved using the intended path.
5. Recovery returns a modified challenge to its expected initial state.
6. The player VM cannot reach networks outside the authorized host-only lab.

Do not label a service-restart check as a full reset unless you also verify that challenge state has returned to its clean baseline.
