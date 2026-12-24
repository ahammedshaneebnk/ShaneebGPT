from langchain_core.utils.uuid import uuid7

def generate_uuid() -> str:
    return str(uuid7())