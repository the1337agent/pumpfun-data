#!/usr/bin/env python3
"""Anaxer live creations/graduations logger. Key via env ANAXER_KEY (free signup console.anaxer.com). Forward-only: start ASAP or lose data."""
import os, sys
if __name__=="__main__":
    if "--help" in sys.argv or "ANAXER_KEY" not in os.environ:
        print(__doc__); sys.exit(0)
    print("Connect WS with ANAXER_KEY per docs.anaxer.com; append daily jsonl. See reports/pumpfun-data-upgrade-2026-12-21.md")
