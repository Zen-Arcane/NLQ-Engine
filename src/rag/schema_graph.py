SCHEMA_GRAPH = {
    "sales_transaction": [
        "product",
        "sales_rep",
        "customer",
        "dim_date",
        "sales_channel"
    ],
    "sales_rep": ["region"],
    "customer": ["region"],
    "product": ["product_category"]
}


def expand_tables(tables, depth=1, allowed_tables=None):
    expanded = set(tables)
    frontier = set(tables)

    for _ in range(depth):
        new_tables = set()

        for t in frontier:
            new_tables.update(SCHEMA_GRAPH.get(t, []))

        if allowed_tables:
            new_tables = {
                t for t in new_tables if t in allowed_tables
            }

        new_tables -= expanded

        expanded.update(new_tables)
        frontier = new_tables

    return expanded