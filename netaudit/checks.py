"""Audit rules. Each function looks for one kind of problem."""


def find_missing_descriptions(device):
    """Return the names of interfaces that have no description."""
    missing = []
    for name, intf in device["interfaces"].items():
        if intf["description"] == "":
            missing.append(name)
    return missing


def find_undefined_vlans(device):
    """Return (interface, vlan) for ports using a VLAN that is not defined."""
    problems = []
    for name, intf in device["interfaces"].items():
        used = list(intf["trunk_vlans"])
        if intf["access_vlan"] is not None:
            used.append(intf["access_vlan"])
        for v in used:
            if v not in device["vlans"]:
                problems.append((name, v))
    return problems


def uses_telnet(device):
    """Return True if Telnet is allowed on the VTY lines."""
    return device["telnet"]


def find_duplicate_ips(devices):
    """Return each IP used more than once, with the ports that use it."""
    seen = {}
    for device in devices:
        for name, intf in device["interfaces"].items():
            ip = intf["ip"]
            if ip is not None:
                if ip not in seen:
                    seen[ip] = []
                seen[ip].append(f"{device['hostname']} {name}")
    duplicates = {}
    for ip, owners in seen.items():
        if len(owners) > 1:
            duplicates[ip] = owners
    return duplicates