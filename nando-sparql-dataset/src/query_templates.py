TEMPLATES = {
    'prefixes': """
    PREFIX nando: <http://nanbyodata.jp/ontology/nando#>
    PREFIX dct: <http://purl.org/dc/terms/>
    PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
    PREFIX skos: <http://www.w3.org/2004/02/skos/core#>
    """,
    
    'basic': {
        'select': "SELECT ?subject WHERE {{\n{patterns}\n}}",
        'patterns': [
            "?subject nando:hasNotificationNumber {id}",
            "?subject dct:identifier ?identifier",
            "?subject rdfs:label ?label",
            "?subject skos:prefLabel ?prefLabel"
        ]
    },
    
    'complex': {
        'optional': "OPTIONAL {{\n{patterns}\n}}",
        'union': "{{\n{pattern1}\n}} UNION {{\n{pattern2}\n}}",
        'subquery': "SELECT ?sub (COUNT(*) as ?count) WHERE {{\n{subquery}\n}} GROUP BY ?sub",
        'filter_ops': {
            'lang': "FILTER(langMatches(lang({var}), '{lang}'))",
            'regex': "FILTER regex({var}, '{pattern}', '{flags}')",
            'comparison': "FILTER({var} {operator} {value})"
        }
    },
    
    'property_paths': {
        'sequence': "?subject (skos:prefLabel|skos:altLabel)/rdfs:seeAlso ?target",
        'inverse': "^skos:closeMatch"
    }
}
