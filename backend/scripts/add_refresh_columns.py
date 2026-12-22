"""Add the columns refresh_faculty.py fills. Safe to run more than once.

Run this BEFORE deploying the model that has these columns: the app selects every
mapped column, so a model ahead of the database breaks every request.

    python scripts/add_refresh_columns.py            # shows what it would do
    python scripts/add_refresh_columns.py --apply
"""

import os
import sys

from sqlalchemy import create_engine, text

STATEMENTS = [
    "ALTER TABLE faculty ADD COLUMN IF NOT EXISTS openalex_id VARCHAR(20)",
    "ALTER TABLE faculty ADD COLUMN IF NOT EXISTS orcid VARCHAR(40)",
    "ALTER TABLE faculty ADD COLUMN IF NOT EXISTS status VARCHAR(20)",
    "ALTER TABLE faculty ADD COLUMN IF NOT EXISTS status_source VARCHAR(20)",
    "ALTER TABLE faculty ADD COLUMN IF NOT EXISTS status_note VARCHAR(255)",
    "ALTER TABLE faculty ADD COLUMN IF NOT EXISTS checked_at TIMESTAMP",
    "CREATE UNIQUE INDEX IF NOT EXISTS ix_faculty_openalex_id ON faculty (openalex_id)",
]


def main(apply: bool):
    url = os.environ.get("DATABASE_URL")
    if not url:
        sys.exit("DATABASE_URL not set")
    for prefix in ("postgres://", "postgresql://"):
        if url.startswith(prefix):
            url = "postgresql+psycopg2://" + url[len(prefix) :]
    engine = create_engine(url)
    for sql in STATEMENTS:
        print(("RUN  " if apply else "WOULD RUN  ") + sql)
    if apply:
        with engine.begin() as conn:  # one transaction: all or nothing
            for sql in STATEMENTS:
                conn.execute(text(sql))
        print("Done.")


if __name__ == "__main__":
    main(apply="--apply" in sys.argv)
