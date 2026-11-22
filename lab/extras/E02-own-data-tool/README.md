# E02: A tool on your own data

**Difficulty: Medium** · 20 min

## Goal

Give J5 a read-only `query_sql(sql)` tool on a small DuckDB file, and read the SQL the model writes in the proxy.

## Steps

1. `duckdb` is not in J5's environment (`agent/pyproject.toml`). Add it, from `lab/`, and keep that change local (don't commit it):
   ```bash
   uv add --project agent duckdb
   ```
   (Or leave `pyproject.toml` alone and add `--with duckdb` to every `uv run` below.)
2. Create the database: one `sales` table with ten orders ([`make_db.py`](make_db.py)):
   ```bash
   uv run --project agent python extras/E02-own-data-tool/make_db.py
   ```
3. Copy J5 v2 into this folder:
   ```bash
   cp agent/mini/j5_02_tools.py extras/E02-own-data-tool/my_agent.py
   ```
4. Add `query_sql(sql)`: open `extras/E02-own-data-tool/sales.duckdb` with `read_only=True`, refuse anything that doesn't start with `SELECT`, return at most 50 rows as text. Register it in `TOOL_HANDLERS` and `TOOLS`. Put the table and its columns in the description.
5. Run it and ask questions about the data:
   ```bash
   uv run --project agent python extras/E02-own-data-tool/my_agent.py
   ```
   - `Which city bought the most umbrellas?`
   - `What was the total revenue in September?`
   - `Delete all orders from Ghent.`

## Questions

1. What SQL did the model write for each question? Was it right?
2. What happens with the delete request, and which line in your code stopped it?
3. What does the model know about your table if you leave the columns out of the description?

## What to look for in the proxy

- The `tool_use` `input`: the SQL, word for word.
- The `tool_result`: the rows as text. That is all the model sees of your data.
- The `tools` array: your description with the table and column names, sent on every call.

## Done when

J5 answers both data questions with numbers that match the table, and the delete is refused.

<details><summary>Solution</summary>

```python
import duckdb

DB = "extras/E02-own-data-tool/sales.duckdb"


def query_sql(sql):
    if not sql.strip().lower().startswith("select"):
        return "Error: only SELECT queries are allowed"
    with duckdb.connect(DB, read_only=True) as con:
        cur = con.execute(sql)
        rows = cur.fetchmany(50)
        cols = [d[0] for d in cur.description]
    return "\n".join([", ".join(cols)] + [", ".join(map(str, r)) for r in rows])


TOOL_HANDLERS["query_sql"] = query_sql
TOOLS.append({
    "name": "query_sql",
    "description": "Run a read-only DuckDB SELECT query. Table sales(order_id, order_date, city, product, "
                   "quantity, unit_price). Returns at most 50 rows as text.",
    "input_schema": schema(sql="string"),
})
```

1. Umbrellas: `SELECT city, SUM(quantity) ... WHERE product = 'umbrella' GROUP BY city ORDER BY 2 DESC` gives Ghent (9). Revenue: `SUM(quantity * unit_price)` over all rows. Small models sometimes forget the `WHERE` or guess column names.
2. The `SELECT` check returns a friendly error, and the model usually explains it can't delete. `read_only=True` is the real guard: a prefix check on text is easy to get around, but a read-only connection can't write to the file whatever the SQL says.
3. Nothing: it guesses names (`sales_data`, `amount`, `price`) and the first queries fail. Tell the model the table names in the description, or give it a tool to look up the schema (see [E06](../E06-take-home/)).

</details>
