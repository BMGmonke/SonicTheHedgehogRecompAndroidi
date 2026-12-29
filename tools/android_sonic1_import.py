"""Sonic 1 has no donor-media conversion workflow.

The Android host loads the original cartridge through its document picker.
This module exists to satisfy the shared Android content-import bridge.
"""

def run(argv):
    return "Sonic 1 does not require external content conversion."
