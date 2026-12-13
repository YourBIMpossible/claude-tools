"""Repo-root pytest config.

Nothing is excluded today: the script-runner tests this list once named were
retired with the Evidence Compiler tooling (#57). Repo test suites are script
runners run as ``python <file>`` by ``tools/gate.py`` (CI and
``tools/release-check.ps1``). If a script whose ``test_*`` functions take
positional arguments returns, add its glob here so a bare ``pytest`` run does
not report it as missing-fixture setup errors.
"""

collect_ignore_glob = [
]
