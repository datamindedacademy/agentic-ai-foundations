"""Create a small DuckDB file for the own-data-tool extra: extras/E02-own-data-tool/sales.duckdb.

Run from lab/ (needs duckdb in the agent environment: uv add --project agent duckdb):
    uv run --project agent python extras/E02-own-data-tool/make_db.py
"""
from pathlib import Path

import duckdb

DB = Path(__file__).parent / "sales.duckdb"
DB.unlink(missing_ok=True)

with duckdb.connect(str(DB)) as con:
    con.execute("""
        CREATE TABLE sales (
            order_id INTEGER, order_date DATE, city VARCHAR, product VARCHAR, quantity INTEGER, unit_price DECIMAL(8, 2)
        )
    """)
    con.execute("""
        INSERT INTO sales VALUES
            (1, '2026-09-01', 'Ghent',    'umbrella',  3, 12.50),
            (2, '2026-09-02', 'Leuven',   'raincoat',  1, 49.00),
            (3, '2026-09-02', 'Brussels', 'umbrella',  5, 12.50),
            (4, '2026-09-05', 'Ghent',    'sunglasses', 2, 25.00),
            (5, '2026-09-07', 'Antwerp',  'umbrella',  4, 12.50),
            (6, '2026-09-08', 'Leuven',   'boots',     2, 79.00),
            (7, '2026-09-10', 'Brussels', 'raincoat',  3, 49.00),
            (8, '2026-09-12', 'Ghent',    'umbrella',  6, 12.50),
            (9, '2026-09-15', 'Antwerp',  'boots',     1, 79.00),
            (10, '2026-09-18', 'Brussels', 'sunglasses', 4, 25.00)
    """)
    print(con.execute("SELECT count(*) FROM sales").fetchone()[0], "rows written to", DB)
