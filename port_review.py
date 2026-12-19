#!/usr/bin/env python3
"""Review a short list of TCP ports on one explicitly supplied host."""
import argparse
import ipaddress
import json
import socket
from concurrent.futures import ThreadPoolExecutor

NOTES={22:'SSH: restrict administrative access and use strong authentication.',80:'HTTP: verify whether unencrypted access is needed.',443:'HTTPS: review certificate, configuration and application updates.',3389:'RDP: limit exposure and enforce strong authentication.'}

def parse_ports(value):
    try:
        ports = sorted(set(int(x.strip()) for x in value.split(',')))
    except ValueError: raise argparse.ArgumentTypeError('Use comma-separated port numbers')
    if not ports or len(ports)>32 or any(not 1<=p<=65535 for p in ports):
        raise argparse.ArgumentTypeError('Specify 1–32 ports between 1 and 65535')
    return ports

def check(host, port, timeout):
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return {'port':port,'result':'open','review':NOTES.get(port,'Identify the service and verify access controls.')}
    except OSError:
        return {'port':port,'result':'no connection','review':'Closed, filtered, unreachable or timed out; this check cannot distinguish them.'}

def main():
    p=argparse.ArgumentParser(description=__doc__,epilog='Use only systems you own or have explicit permission to assess.')
    p.add_argument('host',help='Single authorized hostname or IP')
    p.add_argument('--ports',type=parse_ports,default=parse_ports('22,80,443'),help='Comma-separated TCP ports (max 32)')
    p.add_argument('--timeout',type=float,default=1.0)
    p.add_argument('--authorized',action='store_true',help='Confirm you own the target or have explicit permission')
    a=p.parse_args()
    if not a.authorized: p.error('Pass --authorized only when you have permission to scan this target')
    if not .1<=a.timeout<=10: p.error('timeout must be between 0.1 and 10 seconds')
    with ThreadPoolExecutor(max_workers=8) as pool:
        results=list(pool.map(lambda port:check(a.host,port,a.timeout),a.ports))
    print(json.dumps({'target':a.host,'transport':'TCP','results':results,'note':'Open ports are not by themselves vulnerabilities. Only the chosen ports were tested.'},indent=2))
if __name__=='__main__': main()
