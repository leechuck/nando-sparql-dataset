from SPARQLWrapper import SPARQLWrapper

class QueryExecutor:
    def __init__(self, endpoint: str):
        self.sparql = SPARQLWrapper(endpoint)
        
    def execute_query(self, query: str) -> dict:
        """Execute a SPARQL query and return results"""
        self.sparql.setQuery(query)
        self.sparql.setReturnFormat('json')
        return self.sparql.query().convert()
