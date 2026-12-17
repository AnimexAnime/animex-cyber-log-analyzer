"""ANiMExANiME Universe TECH - Cyber Log Analyzer (defensive only).
Analyze logs YOU own: failed logins, top IPs, HTTP errors. Stdlib only.
Usage: python3 log_analyzer.py auth.log   |   python3 log_analyzer.py --demo
"""
import re, sys
from collections import Counter
IP=re.compile(r'\b(?:\d{1,3}\.){3}\d{1,3}\b')
FAIL=re.compile(r'failed|failure|invalid user|authentication failure|401|403',re.I)
def analyze(lines):
    ips=Counter(); fails=Counter(); errors=Counter(); total=0
    for line in lines:
        total+=1; found=IP.findall(line); ips.update(found)
        if FAIL.search(line): fails.update(found or ['unknown'])
        m=re.search(r'" (\d{3}) ',line)
        if m and int(m.group(1))>=400: errors[m.group(1)]+=1
    print(f'Lines analyzed: {total}')
    print('Top IPs:', ips.most_common(5) or 'none')
    print('Failed-login sources:', fails.most_common(5) or 'none')
    print('HTTP errors:', dict(errors) or 'none')
    for ip,c in fails.items():
        if c>=5: print(f'ALERT: {ip} had {c} failures - consider fail2ban, MFA, strong passwords.')
DEMO=['Failed password for admin from 203.0.113.7 port 22']*6+['Accepted password for user from 192.168.1.5 port 22','GET / HTTP/1.1" 200 1234 from 192.168.1.5','GET /admin HTTP/1.1" 403 10 from 203.0.113.7']
def main():
    if len(sys.argv)<2 or sys.argv[1]=='--demo': print(__doc__); analyze(DEMO); return
    with open(sys.argv[1],encoding='utf-8',errors='ignore') as f: analyze(f)
if __name__=='__main__': main()
