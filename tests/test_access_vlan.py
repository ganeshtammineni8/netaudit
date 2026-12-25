from netaudit import checks
from netaudit.parser import parse_config

SAMPLE = """hostname sw-test-01
vlan 10
 name USERS
interface GigabitEthernet0/1
 description Good port
 switchport mode access
 switchport access vlan 10
interface GigabitEthernet0/2
 description Forgotten port
 switchport mode access
"""


def test_mode_is_read():
    device = parse_config(SAMPLE)
    assert device["interfaces"]["GigabitEthernet0/1"]["mode"] == "access"


def test_access_port_without_vlan_is_found():
    device = parse_config(SAMPLE)
    assert checks.find_access_ports_without_vlan(device) == ["GigabitEthernet0/2"]
