def detect_axes(data, chart_type=None):

    if not data:
        return None, None

    sample = data[0]

    numeric_cols = [
        k for k, v in sample.items()
        if isinstance(v, (int, float))
    ]

    string_cols = [
        k for k, v in sample.items()
        if isinstance(v, str)
    ]

    if chart_type == "scatter":
        if len(numeric_cols) >= 2:
            return numeric_cols[0], numeric_cols[1]
        return None, None

    if string_cols and numeric_cols:
        return string_cols[0], numeric_cols[0]

    return None, None



def detect_output_format(query):

    q = query.lower()

    if "excel" in q:
        return "excel"

    if "pdf" in q:
        return "pdf"

    if "pie" in q:
        return "pie"

    if "histogram" in q:
        return "hist"

    if "line" in q:
        return "line"
    
    if any(k in q for k in ["scatter","scatter plot","scatter chart","scatter diagram"]):
        return "scatter"

    if any(k in q for k in [
        "chart",
        "plot",
        "diagram",
        "visualize",
        "visualisation",
        "visualization",
        "visual",
        "graph"
    ]):
        return "auto"
    
    return "table"


def auto_chart(data):

    if not data:
        return "table"

    sample = data[0]

    numeric_cols = [
        k for k,v in sample.items()
        if isinstance(v,(int,float))
    ]

    string_cols = [
        k for k,v in sample.items()
        if isinstance(v,str)
    ]

    if string_cols and numeric_cols:
        return "bar"

    if len(numeric_cols) >= 2:
        return "scatter"

    return "table"