from dataclasses import dataclass
from typing import Dict

@dataclass
class Document:
    """Represent document page with its content and metadata"""
    page_content: str
    metadata: Dict