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