import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "agents"))


@pytest.fixture
def ticket_dir(tmp_path, monkeypatch):
    """Send tickets to a temporary folder so tests never touch data/tickets/."""
    import dukkan.db as db

    monkeypatch.setattr(db, "TICKET_DIR", tmp_path)
    return tmp_path
