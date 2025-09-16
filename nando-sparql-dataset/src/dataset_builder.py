from .query_generator import QueryGenerator
from .query_executor import QueryExecutor
from .nl_generator import NLGenerator

class DatasetBuilder:
    def __init__(self, endpoint: str):
        self.query_gen = QueryGenerator(endpoint)
        self.query_exec = QueryExecutor(endpoint)
        self.nlg = NLGenerator()
        
    def build_dataset(self, template_name: str, params: dict) -> list:
        """Build a dataset entry with query, results, and NL description"""
        query = self.query_gen.generate_query(template_name, params)
        results = self.query_exec.execute_query(query)
        description = self.nlg.generate_description(results)
        return {
            'query': query,
            'results': results,
            'description': description
        }
