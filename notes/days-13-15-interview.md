# Days 13–15 — Tool literacy, clone, mock

## Day 13 — Names only (authorized labs)

| Tool | Agent is asking |
| nmap | Which ports/services? |
| httpx / whatweb | Live HTTP? What stack? |
| subfinder | Extra hostnames? |
| gobuster / ffuf | Which URL paths exist? |
| nuclei / nikto | Known signatures / server issues? |
| wpscan | WordPress-specific? |
| trivy | Image/IaC known CVEs? |
| prowler | Cloud account misconfig? |

OWASP names: injection, XSS, broken auth, misconfig, sensitive data.

False positives exist. Order: recon → content → scan. Scope or don’t run.

Skip exploit-generator / Ghidra unless asked: sandbox + written authorization.

## Day 14 — Original artifact

Code: [mini_hexstrike/](../mini_hexstrike/). Allowlisted `/run` only. No `/api/command`. Optional `X-API-Token`.

## Day 15 — 45-second answers

See [interview-bank.md](interview-bank.md).
