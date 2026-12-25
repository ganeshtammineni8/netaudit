"""Audit every .cfg file in a folder.

Usage: python3 audit.py configs
"""
import json
import logging
import sys
from pathlib import Path

from netaudit import checks
from netaudit.parser import parse_config


def load_devices(folder):
    """Read and parse every config in the folder."""
    devices = []
    for path in sorted(Path(folder).glob("*.cfg")):
        try:
            devices.append(parse_config(path.read_text()))
        except (OSError, ValueError) as error:
            logging.error("Skipping %s: %s", path.name, error)
    return devices


def run_checks(devices):
    """Run all four checks and return one list of findings."""
    findings = []
    for ip, owners in checks.find_duplicate_ips(devices).items():
        findings.append(f"[duplicate-ip] {ip} used by {', '.join(owners)}")
    for device in devices:
        host = device["hostname"]
        for name in checks.find_missing_descriptions(device):
            findings.append(f"[no-description] {host}: {name}")
        for name, vlan in checks.find_undefined_vlans(device):
            findings.append(f"[undefined-vlan] {host}: {name} uses VLAN {vlan}")
        for name in checks.find_access_ports_without_vlan(device):
            findings.append(f"[no-access-vlan] {host}: {name} has no VLAN")
        if checks.uses_telnet(device):
            findings.append(f"[telnet-enabled] {host}: Telnet is allowed")
    return findings


def main():
    folder = sys.argv[1] if len(sys.argv) > 1 else "configs"
    devices = load_devices(folder)
    findings = run_checks(devices)
    print(f"Audited {len(devices)} devices, {len(findings)} findings")
    for finding in findings:
        print(" ", finding)
    Path("audit_report.json").write_text(json.dumps(findings, indent=2))
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())