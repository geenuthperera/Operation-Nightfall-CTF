# Risk register and mitigations

| Risk | Potential impact | Mitigation / evidence |
|---|---|---|
| Vulnerable service exposed beyond the lab | Unauthorized access or impact to other systems | Bind only to the host-only interface; verify VirtualBox adapters and routes; never bridge to public/campus networks. |
| Challenge credentials or flags leaked | Players bypass stages; credentials may be reused | Keep flags, passwords, PCAP files, `.env`, database backups, and private assets out of Git. Use unique lab-only values. |
| Stage dependency misconfiguration | Players skip intended learning path | Test prerequisite locks with an unsolved account and verify each transition. |
| Service or VM failure | CTF becomes unavailable | systemd restart policies, Docker restart policy, archived configuration and repeatable validation. |
| IP address changes | Challenge URLs and service binds become stale | Centralize host-only address configuration and update challenge URLs/service settings after network changes. |
| Resource exhaustion | Slow or unavailable lab | Monitor host memory and Docker usage during a full playtest; keep VM resource allocation appropriate to the host. |
| Reset does not restore clean state | Subsequent player receives a modified challenge | Verify baseline state after recovery; rebuild/recreate the container when a restart alone is insufficient. |
| External assets unavailable offline | Missing fonts or page content | Prefer self-contained assets and system fonts for the isolated environment. |
