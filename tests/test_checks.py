from netaudit import checks


def make_device(hostname="sw-a", description="User desk", access_vlan=None, ip=None, telnet=False):
    """Build a small made-up switch with one port."""
    port = {"description": description, "access_vlan": access_vlan, "trunk_vlans": [], "ip": ip}
    return {"hostname": hostname, "vlans": {10: "USERS"}, "interfaces": {"Gi0/1": port}, "telnet": telnet}


def test_missing_description_is_found():
    device = make_device(description="")
    assert checks.find_missing_descriptions(device) == ["Gi0/1"]


def test_port_with_description_is_ok():
    device = make_device()
    assert checks.find_missing_descriptions(device) == []


def test_undefined_vlan_is_found():
    device = make_device(access_vlan=40)
    assert checks.find_undefined_vlans(device) == [("Gi0/1", 40)]


def test_defined_vlan_is_ok():
    device = make_device(access_vlan=10)
    assert checks.find_undefined_vlans(device) == []


def test_duplicate_ip_is_found():
    devices = [make_device("sw-a", ip="10.0.0.1"), make_device("sw-b", ip="10.0.0.1")]
    assert checks.find_duplicate_ips(devices) == {"10.0.0.1": ["sw-a Gi0/1", "sw-b Gi0/1"]}


def test_different_ips_are_ok():
    devices = [make_device("sw-a", ip="10.0.0.1"), make_device("sw-b", ip="10.0.0.2")]
    assert checks.find_duplicate_ips(devices) == {}


def test_telnet_is_found():
    assert checks.uses_telnet(make_device(telnet=True)) is True