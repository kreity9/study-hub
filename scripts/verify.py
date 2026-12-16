#!/usr/bin/env python3
"""Run all four section checks: python3 scripts/verify.py"""
import os, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__))
bad = 0
for s in ('verify_py.py', 'verify_llm.py', 'verify_permit.py', 'verify_azure.py'):
    r = subprocess.run([sys.executable, os.path.join(D, s)], capture_output=True, text=True)
    last = [l for l in r.stdout.splitlines() if l.strip()]
    print(f"{s:20s} {'PASS' if r.returncode == 0 else 'FAIL'}  {last[-1] if last and r.returncode else ''}")
    if r.returncode: bad += 1; print(r.stdout[-800:])
sys.exit(1 if bad else 0)
