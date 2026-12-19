#!/usr/bin/env python3
"""Offline URL triage without visiting the URL."""
import argparse
import ipaddress
import json
from urllib.parse import urlsplit

def inspect(url):
    signals = []
    try:
        parsed = urlsplit(url)
        host = parsed.hostname
        _ = parsed.port
        if not host or parsed.scheme.lower() not in ('http', 'https'):
            raise ValueError('Enter a complete HTTP or HTTPS URL')
        host.encode('idna')
    except (ValueError, UnicodeError) as error:
        return {'input': url, 'valid': False, 'error': str(error)}
    if parsed.scheme.lower() != 'https':
        signals.append('HTTP lacks transport encryption; HTTPS alone does not establish trust')
    if parsed.username is not None:
        signals.append('User information before @ can conceal the real destination')
    try:
        ipaddress.ip_address(host)
        signals.append('Host is an IP address rather than a domain name')
    except ValueError:
        pass
    if len(url) > 120:
        signals.append('Long URL: inspect the full destination')
    if 'xn--' in host.lower() or any(ord(ch) > 127 for ch in host):
        signals.append('Internationalized hostname: inspect for lookalike characters')
    if host.count('.') >= 4:
        signals.append('Many subdomains can obscure the destination')
    return {'input': url, 'valid': True, 'host': host, 'signals': signals, 'note': 'Heuristics are not a verdict. Verify through a trusted channel.'}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('urls', nargs='+')
    args = p.parse_args()
    print(json.dumps([inspect(url) for url in args.urls], ensure_ascii=False, indent=2))
if __name__ == '__main__': main()
