# legal_assistant/__init__.py
"""
AI Legal Assistant Package

A comprehensive AI-powered legal research and case preparation system
built with CrewAI featuring 8 specialized legal research agents.
"""

__version__ = "1.0.0"
__author__ = "AI Legal Assistant Team"
__description__ = "Automated legal research and case preparation system"

from .crew import LegalAssistant, SerperSearch
from .utils import (
    validate_inputs,
    create_output_directory, 
    format_case_reference,
    validate_jurisdiction,
    create_legal_template,
    extract_legal_citations,
    format_legal_document
)

__all__ = [
    "LegalAssistant",
    "SerperSearch", 
    "validate_inputs",
    "create_output_directory",
    "format_case_reference",
    "validate_jurisdiction",
    "create_legal_template",
    "extract_legal_citations",
    "format_legal_document"
]