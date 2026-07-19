#!/usr/bin/env python3
"""Drive surge.sh login + deploy via pexpect."""
import pexpect
import sys
import secrets
import string

EMAIL = "ai.signal.bot.2026@gmail.com"
PASSWORD = "AISignal2026!Secure"
DOMAIN = f"ai-signal-{''.join(secrets.choice(string.ascii_lowercase + string.digits) for _ in range(6))}.surge.sh"

print(f"[+] Target domain: {DOMAIN}", flush=True)

# Step 1: Login
print("[+] Starting surge login...", flush=True)
child = pexpect.spawn("surge login", encoding="utf-8", timeout=30)
try:
    child.expect("email:", timeout=20)
    child.sendline(EMAIL)
    child.expect("password:", timeout=20)
    child.sendline(PASSWORD)
    child.expect(pexpect.EOF, timeout=30)
    print("[+] Login output:", child.before.strip()[-300:], flush=True)
except Exception as e:
    print(f"[-] Login failed: {e}", flush=True)
    print(f"[-] Before: {child.before}", flush=True)
    sys.exit(1)

# Step 2: Verify login
child = pexpect.spawn("surge whoami", encoding="utf-8", timeout=15)
try:
    child.expect(pexpect.EOF, timeout=15)
    print("[+] whoami:", child.before.strip()[-200:], flush=True)
except Exception as e:
    print(f"[-] whoami failed: {e}", flush=True)

# Step 3: Deploy
print(f"[+] Deploying to {DOMAIN}...", flush=True)
child = pexpect.spawn(f"surge . {DOMAIN}", encoding="utf-8", timeout=120)
try:
    index = child.expect(["project path", "domain:", pexpect.EOF], timeout=60)
    if index == 1:
        child.sendline(DOMAIN)
    child.expect(pexpect.EOF, timeout=120)
    output = child.before
    print("[+] Deploy output:", output[-600:], flush=True)
except Exception as e:
    print(f"[-] Deploy failed: {e}", flush=True)
    print(f"[-] Before: {child.before}", flush=True)

print(f"\n[=] PUBLIC URL: https://{DOMAIN}", flush=True)
with open("/workspace/public_url.txt", "w") as f:
    f.write(f"https://{DOMAIN}\n")
