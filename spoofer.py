#!/usr/bin/env python3
import subprocess
import sys
import time

tunnel_proc = subprocess.Popen(
        ["sudo", "venv/bin/pymobiledevice3", "lockdown", "start-tunnel"],
        stdout=subprocess.PIPE,
        text=True,
        bufsize=1,
)

rsd_line = None
for line in tunnel_proc.stdout:
    line = line.strip()
    print(line)
    if line.startswith("--rsd"):
        rsd_line = line
        break


lat = -33.41356614076812
lon = 151.46136333497572

spoofer_proc = subprocess.run(
        [f"pymobiledevice3 developer dvt simulate-location set {rsd_line} -- {lat} {lon}"],
        text=True,
        shell=True
)
