from netaudit.parser import parse_config

SAMPLE = """hostname sw-test-01
vlan 10
 name USERS
interface GigabitEthernet0/1
 description User desk
 switchport access vlan 10
interface GigabitEthernet0/24
 switchport trunk allowed vlan 10,99
interface Vlan99
 ip address 10.10.99.50 255.255.255.0
line vty 0 4
 transport input telnet ssh
"""


def test_hostname():
    device = parse_config(SAMPLE)
    assert device["hostname"] == "sw-test-01"


def test_vlans():
    device = parse_config(SAMPLE)
    assert device["vlans"] == {10: "USERS"}


def test_access_port():
    port = parse_config(SAMPLE)["interfaces"]["GigabitEthernet0/1"]
    assert port["description"] == "User desk"
    assert port["access_vlan"] == 10


def test_trunk_port():
    port = parse_config(SAMPLE)["interfaces"]["GigabitEthernet0/24"]
    assert port["trunk_vlans"] == [10, 99]


def test_ip_address():
    port = parse_config(SAMPLE)["interfaces"]["Vlan99"]
    assert port["ip"] == "10.10.99.50"


def test_telnet():
    device = parse_config(SAMPLE)
    assert device["telnet"] is True