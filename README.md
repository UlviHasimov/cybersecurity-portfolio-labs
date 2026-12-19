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
