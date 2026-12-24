"""Turn Cisco IOS style config text into a Python dictionary."""


def parse_config(text):
    """Return one device as a dictionary."""
    device = {"hostname": None, "vlans": {}, "interfaces": {}, "telnet": False}
    for line in text.splitlines():
        if line.startswith("hostname "):
            device["hostname"] = line.split()[1]
        elif line.startswith(" transport input") and "telnet" in line:
            device["telnet"] = True
        elif line.startswith("vlan "):
            current_vlan = int(line.split()[1])
            device["vlans"][current_vlan] = ""
        elif line.startswith(" name "):
            device["vlans"][current_vlan] = line.split()[1]
    return device