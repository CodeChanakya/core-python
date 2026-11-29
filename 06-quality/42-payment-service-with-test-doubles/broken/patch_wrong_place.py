import sys
from time import sleep as _sleep
from unittest.mock import patch


def wait():
    _sleep(0)           # this module has its own name for sleep, taken when it was imported


me = sys.modules[__name__]

with patch("time.sleep") as patched:
    wait()
print("patched time.sleep, wait() used the replacement:", patched.call_count == 1)

with patch.object(me, "_sleep") as patched:
    wait()
print("patched the name wait() looks up      :", patched.call_count == 1)
print("Patch the name where it is USED, not where it was defined.")
