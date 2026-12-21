# Cybersecurity Portfolio Labs

Hands-on defensive security exercises covering URL triage, risk assessment, monitoring and security hygiene. These are learning projects built with fictional data, not real incidents or client engagements.

## Live dashboard

[**Open the security monitoring demo →**](https://ulvihasimov.github.io/cybersecurity-portfolio-labs/dashboard.html)

![Security monitoring dashboard showing fictional SSH activity](dashboard-preview.png)

Explore a fictional SSH event timeline, filter results and compare source activity. This is a fixed demonstration dataset, not live monitoring or automatic attack detection. It runs in your browser without sending event data to a server.

## Projects

| Exercise | What it demonstrates | Files |
| --- | --- | --- |
| Phishing URL triage | Offline checks for potentially misleading URL patterns | [phishing_checker.py](phishing_checker.py) |
| Risk assessment | A 5 × 5 risk register and treatment priorities for a fictional retailer | [Assessment](risk-assessment.md) · [Register](risk-register.csv) |
| Password hygiene | Local guidance and an optional breach-corpus lookup | [password_check.py](password_check.py) |
| TCP port review | Limited review of selected TCP ports on an authorized host | [port_review.py](port_review.py) |
| SSH investigation | Event triage and an analyst playbook | [Separate SOC lab](https://github.com/UlviHasimov/soc-investigation-lab) |

## Try the Python tools

Python 3 is required; no third-party packages are needed.

```bash
python3 phishing_checker.py "http://192.0.2.1/login"
python3 password_check.py
python3 port_review.py 127.0.0.1 --ports 22,80,443 --authorized
python3 -m unittest -v
```

The URL checks are heuristics, not proof of safety or maliciousness. The password tool offers an optional `--check-breach` lookup: only the first five SHA-1 hash characters are sent to Have I Been Pwned, which can still see the requester’s IP and prefix. SHA-1 is used for API compatibility, not password storage; zero matches do not guarantee safety. Only scan hosts you own or are explicitly authorized to assess. An open port alone does not establish a vulnerability.

## Testing

Python tests run locally with `python3 -m unittest -v` and automatically on GitHub through Actions. The tests use artificial breach responses and a local listener.


## Link Lens — interactive URL triage

[Try Link Lens](https://ulvihasimov.github.io/cybersecurity-portfolio-labs/url-triage.html) to inspect URL structure locally without opening a suspicious link. It highlights patterns for review, not a safety verdict. Run `node --test url-triage.test.js` to check its behavior.


## Header Review Lab

[Try Header Review](https://ulvihasimov.github.io/cybersecurity-portfolio-labs/header-review.html) to review pasted response headers offline. It checks for common header names without contacting a website. Results are educational presence checks, not a security verdict. Run `node --test header-review.test.js` for tests.
