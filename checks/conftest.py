"""The environment the checks run in."""
import os

# A failing test can print its environment, and pytest then writes it into the log. Only these names stay, so a key from
# the shell that starts the suite cannot get there.
_KEPT_NAMES = frozenset((
    "PATH", "HOME", "TMPDIR", "LANG", "TERM", "TZ", "USER", "LOGNAME", "SHELL", "VIRTUAL_ENV", "CI", "GITHUB_ACTIONS",
    "SSL_CERT_FILE", "SSL_CERT_DIR", "HERMES_HOME",
    "LC_ALL", "LC_CTYPE", "LC_COLLATE", "LC_MESSAGES", "LC_MONETARY", "LC_NUMERIC", "LC_TIME",
    "PYTHONPATH", "PYTHONHOME", "PYTHONHASHSEED", "PYTHONUTF8", "PYTHONIOENCODING", "PYTHONUNBUFFERED", "PYTHONWARNINGS",
    "PYTHONDONTWRITEBYTECODE", "PYTHONPYCACHEPREFIX",
    "PYTEST_ADDOPTS", "PYTEST_PLUGINS", "PYTEST_DISABLE_PLUGIN_AUTOLOAD", "PYTEST_DEBUG_TEMPROOT", "PYTEST_VERSION",
    "PYTEST_CURRENT_TEST", "PYTEST_XDIST_WORKER", "PYTEST_XDIST_WORKER_COUNT", "PYTEST_XDIST_TESTRUNUID",
    # Windows cannot start a process or find its folders without these.
    "SYSTEMROOT", "SYSTEMDRIVE", "WINDIR", "COMSPEC", "PATHEXT", "TEMP", "TMP", "USERPROFILE", "USERNAME", "APPDATA",
    "LOCALAPPDATA", "PROGRAMDATA", "PROGRAMFILES",
))
for _name in list(os.environ):
    if _name.upper() not in _KEPT_NAMES:
        del os.environ[_name]
