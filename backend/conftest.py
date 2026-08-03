import os
import sys

# Ensure the backend package root is importable so that ``utils`` and ``model``
# packages resolve regardless of the directory pytest is invoked from.
BACKEND_ROOT = os.path.dirname(os.path.abspath(__file__))
if BACKEND_ROOT not in sys.path:
    sys.path.insert(0, BACKEND_ROOT)
