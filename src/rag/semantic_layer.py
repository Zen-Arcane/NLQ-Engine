SEMANTIC_METRICS = {

    # =====================================================
    # REVENUE / SALES METRICS
    # =====================================================

    "revenue": {
        "tables": ["sales_transaction", "product"],
        "formula": "SUM(quantity * selling_price * (1 - discount_percent/100))"
    },

    "gross_sales": {
        "tables": ["sales_transaction", "product"],
        "formula": "SUM(quantity * selling_price)"
    },

    "net_sales": {
        "tables": ["sales_transaction", "product"],
        "formula": "SUM(quantity * selling_price * (1 - discount_percent/100))"
    },

    "total_discount": {
        "tables": ["sales_transaction", "product"],
        "formula": "SUM(quantity * selling_price * (discount_percent/100))"
    },

    "revenue_per_unit": {
        "tables": ["sales_transaction", "product"],
        "formula": "SUM(quantity * selling_price * (1 - discount_percent/100)) / SUM(quantity)"
    },

    # =====================================================
    # QUANTITY / VOLUME METRICS
    # =====================================================

    "quantity": {
        "tables": ["sales_transaction"],
        "formula": "SUM(quantity)"
    },

    "average_quantity_per_order": {
        "tables": ["sales_transaction"],
        "formula": "SUM(quantity) / COUNT(DISTINCT transaction_id)"
    },

    "units_per_order": {
        "tables": ["sales_transaction"],
        "formula": "SUM(quantity) / COUNT(DISTINCT transaction_id)"
    },

    # =====================================================
    # ORDER METRICS
    # =====================================================

    "total_orders": {
        "tables": ["sales_transaction"],
        "formula": "COUNT(DISTINCT transaction_id)"
    },

    "average_order_value": {
        "tables": ["sales_transaction", "product"],
        "formula": "SUM(quantity * selling_price * (1 - discount_percent/100)) / COUNT(DISTINCT transaction_id)"
    },

    "revenue_per_order": {
        "tables": ["sales_transaction", "product"],
        "formula": "SUM(quantity * selling_price * (1 - discount_percent/100)) / COUNT(DISTINCT transaction_id)"
    },

    "average_items_per_order": {
        "tables": ["sales_transaction"],
        "formula": "AVG(quantity)"
    },

    # =====================================================
    # CUSTOMER METRICS
    # =====================================================

    "total_customers": {
        "tables": ["sales_transaction", "customer"],
        "formula": "COUNT(DISTINCT customer_id)"
    },

    "revenue_per_customer": {
    "tables": ["sales_transaction", "product", "customer"],
    "formula": "SUM(quantity * selling_price * (1 - discount_percent/100))",
    "base_entity": "customer",
    "aggregation": "AVG"
    },

    "orders_per_customer": {
        "tables": ["sales_transaction", "customer"],
        "formula": "COUNT(DISTINCT transaction_id) / COUNT(DISTINCT customer_id)"
    },

    # =====================================================
    # DISCOUNT METRICS
    # =====================================================

    "average_discount_percent": {
        "tables": ["sales_transaction"],
        "formula": "AVG(discount_percent)"
    },

    "max_discount_percent": {
        "tables": ["sales_transaction"],
        "formula": "MAX(discount_percent)"
    },

    "min_discount_percent": {
        "tables": ["sales_transaction"],
        "formula": "MIN(discount_percent)"
    },
    "most_selling": {
    "tables": ["sales_transaction", "product"],
    "formula": "SUM(quantity)"
    },
     "top_selling": {
    "tables": ["sales_transaction", "product"],
    "formula": "SUM(quantity)"
    }

}


def detect_metrics(query: str):
    query = query.lower()
    found = []

    SYNONYMS = {
        "quantity": ["quantity", "stock", "stocks", "units", "number of units"],
        "revenue": ["revenue", "sales", "income"],
        "total_orders": ["orders", "number of orders"]
    }

    for metric, synonyms in SYNONYMS.items():
        for word in synonyms:
            if word in query:
                found.append(metric)
                break

    for metric in SEMANTIC_METRICS:
        if metric in query:
            found.append(metric)

    return list(set(found))


def required_tables_from_metrics(metrics):
    tables = set()

    for m in metrics:
        tables.update(SEMANTIC_METRICS[m]["tables"])

    return tables