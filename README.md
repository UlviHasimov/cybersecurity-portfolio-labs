# Cybersecurity portfolio labs

Three defensive learning exercises using fictional scenarios. This is practice work, not an actual incident, client engagement or employment experience.

## Offline phishing URL triage

`phishing_checker.py` explains suspicious URL patterns **without opening the link or sending data externally**. It checks HTTP, IP hosts, URL userinfo, length, internationalized domains and deep subdomains. These heuristics do not prove a URL safe or malicious, reliably identify fake domains, or establish reputation.

```bash
python3 phishing_checker.py 'http://192.0.2.1/login' 'https://trusted.example@evil.example/'
python3 -m unittest -v
```

## Risk assessment

Read [risk-assessment.md](risk-assessment.md) and open [risk-register.csv](risk-register.csv) in Excel or Sheets. A fictional retailer's risks are scored on a 5 × 5 matrix, with mitigation, ownership and verification steps. Scores are illustrative.

## Security monitoring dashboard

Open [dashboard.html](dashboard.html) in a browser after downloading the files. It displays synthetic SSH events, source counts and a filterable timeline. It runs locally and makes no network requests. Its fixed sample dataset demonstrates presentation, not live monitoring or automatic detection.

## Related work

[SSH authentication triage lab](https://github.com/UlviHasimov/soc-investigation-lab) contains the separate log analysis exercise.

## Password hygiene and breach lookup

Run `python3 password_check.py` for local guidance or add `--check-breach` to opt in to a Have I Been Pwned lookup. Input is hidden and not saved. Only the first five SHA-1 hash characters are sent to the service, which still sees your IP and that prefix. SHA-1 is used for API compatibility, not password storage. No result or zero matches does not prove a password safe.

## Authorized TCP port review

Run `python3 port_review.py 127.0.0.1 --ports 22,80,443 --authorized` on systems you own or have explicit permission to assess. The tool checks up to 32 chosen TCP ports on one host. No connection may mean closed, filtered or unreachable; an open port alone does not establish a vulnerability.

Run `python3 -m unittest -v` to test both tools; tests use synthetic breach responses and a local listener.
