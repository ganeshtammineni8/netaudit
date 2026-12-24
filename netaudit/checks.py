"""Audit rules. Each function looks for one kind of problem."""


def find_missing_descriptions(device):
    """Return the names of interfaces that have no description."""
    missing = []
    for name, intf in device["interfaces"].items():
        if intf["description"] == "":
            missing.append(name)
    return missing