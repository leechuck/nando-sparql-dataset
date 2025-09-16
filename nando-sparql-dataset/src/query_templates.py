TEMPLATES = {
    'basic_query': """
    SELECT ?subject ?predicate ?object
    WHERE {{
        ?subject ?predicate ?object .
        {filters}
    }}
    LIMIT {limit}
    """
}
