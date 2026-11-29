#!/usr/bin/env python3
import subprocess
import sys
import time

#def run_cmd(command):
#    result = subprocess.run(command, shell=True, capture_output=True, text=True)
#    return result.stdout.strip(), result.returncode

def activate_spoof(lat, lon):
    print("[*] Starting tunnel")
    out, code = run_cmd("sudo pymobiledevice3 lockdown start-tunnel")
    if code != 0:
        print(f"[-] Error starting tunnel: {out}")
        return False

    print(f"[*] Setting location to ({lat}, {lon})...")
    out, code = run_cmd(f"pymobiledevice3 developer dvt simulate-location set --rsd {rsd_addr} {rsd_port} -- {lat} {lon}")
    if code != 0:
        print(f"[-] Error setting location: {out}")
        return False

    print("[+] Location successfully overridden.")
    return True

def clear_spoof():
    print("[*] Clearing location override...")
    run_cmd("pymobiledevice3 location clear")
    print("[+] Location reset to true GPS.")

if __name__ == "__main__":
    LAT = -33.41356614076812
    LON = 151.46136333497572
    
    if len(sys.argv) > 1 and sys.argv[1] == "off":
        clear_spoof()
    else:
        activate_spoof(LAT, LON)
