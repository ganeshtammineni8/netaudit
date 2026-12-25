# netaudit

Reads Cisco IOS style switch configs from a folder and reports five common problems:

- the same IP address used on more than one interface
- ports using a VLAN that is not defined on the switch
- interfaces with no description
- access ports with no VLAN set, which fall into VLAN 1
- Telnet allowed on the VTY lines

## Install

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

## Run

    python3 audit.py configs

## Example output

    Audited 4 devices, 4 findings
      [duplicate-ip] 10.10.99.11 used by sw-acc-01 Vlan99, sw-acc-02 Vlan99
      [no-description] sw-acc-01: GigabitEthernet0/3
      [undefined-vlan] sw-acc-02: GigabitEthernet0/2 uses VLAN 40
      [telnet-enabled] sw-acc-02: Telnet is allowed

The findings are also saved to `audit_report.json`. The exit code is 1 when there are
findings and 0 when there are none, so a pipeline can block a change.

## How it works

- `netaudit/parser.py` turns config text into a Python dictionary
- `netaudit/checks.py` looks for problems in that dictionary
- `audit.py` runs everything and prints the report

## Tests

    python3 -m pytest -q

## Notes

The configs