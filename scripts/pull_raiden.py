#!/usr/bin/env python3
"""Raiden Terminal API puller. Key via env RAIDEN_KEY (wallet-sign at terminal.raiden.wtf/account, 200k trial credits)."""
import os, sys, json, urllib.request
BASE="https://terminal.raiden.wtf/api"
def get(path):
    req=urllib.request.Request(BASE+path,headers={"X-API-Key":os.environ["RAIDEN_KEY"]})
    with urllib.request.urlopen(req) as r: return json.load(r)
if __name__=="__main__":
    if "--help" in sys.argv or "RAIDEN_KEY" not in os.environ:
        print(__doc__); print("usage: RAIDEN_KEY=... pull_raiden.py /account/balance"); sys.exit(0)
    print(json.dumps(get(sys.argv[1] if len(sys.argv)>1 else "/account/balance"),indent=2)[:4000])
