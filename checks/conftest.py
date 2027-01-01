"""The environment the checks run in."""
import os

# A failing test can print its environment, and pytest then writes it into the log. Only these names stay, so a key from
# the shell that starts the suite cannot get there.
_KEPT_NAMES = frozenset((
    "PATH", "HOME", "TMPDIR", "LANG", "TERM", "TZ", "USER", "LOGNAME", "SHELL", "VIRTUAL_ENV", "CI", "GITHUB_ACTIONS",
    "SSL_CERT_FILE", "SSL_CERT_DIR", "HERMES_HOME",
    # Windows cannot start a process or find its folders without these.
    "SYSTEMROOT", "SYSTEMDRIVE", "WINDIR", "COMSPEC", "PATHEXT", "TEMP", "TMP", "USERPROFILE", "USERNAME", "APPDATA",
    "LOCALAPPDATA", "PROGRAMDATA", "PROGRAMFILES",
))
for _name in list(os.environ):
    if _name.upper() not in _KEPT_NAMES and not _name.upper().startswith(("LC_", "PYTHON", "PYTEST_")):
        del os.environ[_name]
