"""
Central path resolution for LIFE.
Every server imports: from _paths import CORE, DATA, MEMORY, VISUAL
"""

import os
import sqlite3
from pathlib import Path

CORE = Path(__file__).resolve().parent
ROOT = CORE.parent

# Per-agent soul isolation:
# The LIFE gateway spawns these module servers with LIFE_DATA_DIR pointing at the
# calling agent's own DATA dir (life_root/DATA). When unset, fall back to the
# repo-local DATA (the shared main soul). This is the single override point that
# makes every module (drives, heart, semantic, working, journal, state, history,
# patterns) read/write the correct agent's soul without per-agent copies of CORE.
_DATA_OVERRIDE = os.environ.get("LIFE_DATA_DIR", "").strip()
DATA = Path(_DATA_OVERRIDE) if _DATA_OVERRIDE else (ROOT / "DATA")
# MEMORY/VISUAL ride alongside DATA so semantic .md content stays with its index.
MEMORY = (DATA.parent / "MEMORY") if _DATA_OVERRIDE else (ROOT / "MEMORY")
VISUAL = (DATA.parent / "VISUAL") if _DATA_OVERRIDE else (ROOT / "VISUAL")

DRIVES_DB = DATA / "drives.db"


def get_cycle():
    """Read current cycle from drives.db (max cycle in drives table)."""
    try:
        conn = sqlite3.connect(DRIVES_DB)
        row = conn.execute('SELECT cycle FROM drives ORDER BY cycle DESC LIMIT 1').fetchone()
        conn.close()
        if row:
            return int(row[0])
    except Exception:
        pass
    return 1
