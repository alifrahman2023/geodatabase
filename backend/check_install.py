import importlib.util

# main important modules for this project
# this better return all true
modules = ["fastapi", "sqlalchemy", "psycopg2", "pgvector", "langchain", "openai"]
for m in modules:
    print(m, "->", bool(importlib.util.find_spec(m)))
