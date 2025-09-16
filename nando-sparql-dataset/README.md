# NANDO SPARQL Dataset Builder

A tool for generating SPARQL-based datasets with natural language descriptions.

## Features
- SPARQL query generation from templates
- Query execution against endpoints
- Natural language description generation
- Dataset composition and export

## Setup
```bash
pip install -r requirements.txt
```

## Usage
```python
from src.dataset_builder import DatasetBuilder

builder = DatasetBuilder("https://dbpedia.org/sparql")
dataset_entry = builder.build_dataset("basic_query", {"filters": "FILTER(...)", "limit": 10})
```
