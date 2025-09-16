from .query_templates import TEMPLATES

class QueryGenerator:
    def __init__(self, endpoint: str):
        self.endpoint = endpoint
        
    def generate_query(self, template_name: str, params: dict) -> str:
        """Generate a SPARQL query from a template with parameters"""
        template = TEMPLATES.get(template_name)
        if not template:
            raise ValueError(f"Unknown template: {template_name}")
        return template.format(**params)
