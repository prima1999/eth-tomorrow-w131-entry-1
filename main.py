#!/usr/bin/env python3
"""ETH Tomorrow price call: one sharp call, written to /output/entry.txt."""

import os

ENTRY = (
    "ETH slides from $1,432 back toward $1,300 tomorrow as spot "
    "ETF outflows stretch to a 15th straight session after $957 "
    "million fled since November 16; the call is dead if ETH "
    "closes above $1,500."
)


def build_call():
    call = " ".join(ENTRY.split())
    if not 1 <= len(call) <= 240:
        raise SystemExit("entry must be 1-240 characters")
    return call


def main():
    call = build_call()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(call)


if __name__ == "__main__":
    main()
