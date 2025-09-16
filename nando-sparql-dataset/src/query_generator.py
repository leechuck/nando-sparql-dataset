from .query_templates import TEMPLATES
import random
from string import Template

class QueryGenerator:
    def __init__(self, endpoint: str):
        self.endpoint = endpoint
        self.prefixes = TEMPLATES['prefixes']
        
    def generate_query(self, template_name: str, params: dict) -> str:
        """Generate a SPARQL query with NANDO schema support"""
        self.validate_template_params(template_name, params)
        
        query = [self.prefixes]
        
        if template_name == 'basic':
            select_clause = TEMPLATES['basic']['select']
            patterns = self._generate_basic_patterns(params)
            filters = self._generate_random_filters(var_name='?label')
            query_body = select_clause.format(patterns=f"{patterns}\n{filters}".strip())
        elif template_name == 'advanced':
            query_body = self._generate_complex_query(params)
            
        query.append(query_body)
        return "\n".join(query)
    
    def _generate_basic_patterns(self, params: dict) -> str:
        """Generate basic triple patterns with NANDO properties"""
        patterns = []
        for pattern in TEMPLATES['basic']['patterns']:
            try:
                patterns.append(pattern.format(**params))
            except KeyError:
                continue
        return "\n".join(f"    {p} ." for p in patterns)
    
    def _generate_complex_query(self, params: dict) -> str:
        """Generate complex query with optional features"""
        # Implement subqueries, property paths, and unions
        pass
    
    def _generate_random_filters(self, var_name: str) -> str:
        """Generate random FILTER clauses based on template"""
        filters = []
        if random.random() > 0.5:
            filters.append(TEMPLATES['complex']['filter_ops']['lang'].format(
                var=var_name, lang=random.choice(['en', 'ja', 'fr'])
            ))
        if random.random() > 0.5:
            filters.append(TEMPLATES['complex']['filter_ops']['regex'].format(
                var=var_name, pattern='.*data.*', flags='i'
            ))
        return "\n".join(f"    {f}" for f in filters)
    
    def validate_template_params(self, template_name: str, params: dict):
        """Validate required parameters for each template"""
        required_params = {
            'basic': ['id'],
            'advanced': ['subject', 'predicate']
        }
        
        if template_name not in TEMPLATES:
            raise ValueError(f"Invalid template: {template_name}")
            
        missing = [p for p in required_params.get(template_name, []) 
                  if p not in params]
        if missing:
            raise ValueError(f"Missing required parameters: {missing}")
            
    def generate_parametrized_query(self, complexity: str = 'medium') -> str:
        """Generate query with parameterized complexity"""
        complexity_levels = {
            'simple': {'patterns': 2, 'filters': 0},
            'medium': {'patterns': 4, 'filters': 1},
            'complex': {'patterns': 6, 'filters': 2}
        }
        params = complexity_levels[complexity]
        return self.generate_query('basic', params)
