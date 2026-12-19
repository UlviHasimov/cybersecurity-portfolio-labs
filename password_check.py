#!/usr/bin/env python3
"""Local passphrase guidance with optional Have I Been Pwned breach lookup."""
import argparse
import getpass
import hashlib
import math
import re
import urllib.error
import urllib.request

COMMON = {'password', '123456', 'qwerty', 'letmein', 'admin', 'welcome'}

def advice(password):
    messages = []
    if len(password) < 15: messages.append('Use at least 15 characters; a longer unique passphrase is better.')
    if len(password) > 1024: messages.append('Very long input; check the target service supports it.')
    if password.lower() in COMMON or re.fullmatch(r'(.)\1+', password): messages.append('Avoid common or repeated passwords.')
    if re.fullmatch(r'\d+', password): messages.append('Avoid a password composed only of digits.')
    if not messages: messages.append('Length looks reasonable; this cannot establish uniqueness or resistance to guessing.')
    return messages

def lookup(password, opener=urllib.request.urlopen):
    digest = hashlib.sha1(password.encode('utf-8')).hexdigest().upper()
    req = urllib.request.Request('https://api.pwnedpasswords.com/range/' + digest[:5], headers={'User-Agent':'SecurityLearningLab/1.0', 'Add-Padding':'true'})
    with opener(req, timeout=10) as response:
        data = response.read(2_000_000).decode('ascii')
    for line in data.splitlines():
        suffix, sep, count = line.partition(':')
        if sep and suffix.upper() == digest[5:]: return int(count)
    return 0

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--check-breach', action='store_true', help='Opt in to a HIBP lookup; sends only the first 5 SHA-1 hex characters')
    args = p.parse_args()
    password = getpass.getpass('Password or passphrase (not displayed): ')
    if not password:
        print('Empty input; no check performed.'); return
    print('\n'.join(advice(password)))
    if args.check_breach:
        try:
            count = lookup(password)
            print(f'Breach corpus count: {count}.')
            print('A zero count does not prove a password is safe or unique.')
        except (OSError, ValueError, UnicodeError) as error:
            print(f'Breach check failed; status unknown: {error}')
if __name__ == '__main__': main()
