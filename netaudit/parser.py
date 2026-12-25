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
        elif line.startswith("interface "):
            current_intf = line.split()[1]
            device["interfaces"][current_intf] = {"description": "", "mode": None, "access_vlan": None, "trunk_vlans": [], "ip": None}
        elif line.startswith(" description "):
            device["interfaces"][current_intf]["description"] = line.split(maxsplit=1)[1]
        elif line.startswith(" switchport mode "):
            device["interfaces"][current_intf]["mode"] = line.split()[2]
        elif line.startswith(" switchport access vlan "):
            device["interfaces"][current_intf]["access_vlan"] = int(line.split()[3])
        elif line.startswith(" switchport trunk allowed vlan "):
            for v in line.split()[4].split(","):
                device["interfaces"][current_intf]["trunk_vlans"].append(int(v))
        elif line.startswith(" ip address "):
            device["interfaces"][current_intf]["ip"] = line.split()[2]
    return device