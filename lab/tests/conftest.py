"""Make the test suite import ``om_lab`` from this repo, not the environment.

The repo is also installed editable into the venv, and that install
can point at an older checkout: the venv's copy predates
``citation_check`` entirely, and Lumi's copy was at dev ``4aedbea``
(the e14q code, before the e14r extension). From the repo root
without ``PYTHONPATH=lab``, ``import om_lab`` resolved to the
installed copy, so the two tests that exercise the e14r behaviour
failed (2 failed / 9 passed) while the other nine — whose expected
behaviour is identical in the old and new code — passed. From
``lab/`` the current working directory put this repo's ``lab/``
first, so all eleven passed.

pytest loads this file before importing any test module, so putting
this repo's ``lab/`` first on ``sys.path`` here makes every test
module import the code under test, from the repo root and from
``lab/``, alone and in the full suite, with or without PYTHONPATH.
It changes nothing about what the tests assert.
"""

import sys
from pathlib import Path

_LAB = str(Path(__file__).resolve().parent.parent)
if _LAB not in sys.path:
    sys.path.insert(0, _LAB)
