import os
import re
from datetime import datetime
from pathlib import Path


def validate_inputs(
    case_title: str,
    case_type: str,
    jurisdiction: str,
    case_description: str,
    client_name: str,
    opposing_party: str,
    priority_areas: str,
    available_docs: str,
    urgency: int
):
    """Validate and sanitize legal case inputs."""
    validated = {}

    # Validate case title
    case_title = case_title.strip()
    if not case_title:
        raise ValueError("Case title cannot be empty")
    validated["case_title"] = case_title

    # Validate case type
    case_type = case_type.strip()
    if not case_type:
        raise ValueError("Case type cannot be empty")
    validated["case_type"] = case_type

    # Validate jurisdiction
    jurisdiction = jurisdiction.strip()
    if not jurisdiction:
        raise ValueError("Jurisdiction cannot be empty")
    validated["jurisdiction"] = jurisdiction

    # Validate case description
    case_description = case_description.strip()
    if not case_description:
        raise ValueError("Case description cannot be empty")
    if len(case_description) < 20:
        raise ValueError("Case description must be at least 20 characters")
    validated["case_description"] = case_description

    # Validate client name
    client_name = client_name.strip()
    if not client_name:
        client_name = "Confidential Client"
    validated["client_name"] = client_name

    # Validate opposing party
    opposing_party = opposing_party.strip()
    if not opposing_party:
        opposing_party = "To Be Determined"
    validated["opposing_party"] = opposing_party

    # Validate priority areas
    priority_areas = priority_areas.strip()
    if not priority_areas:
        priority_areas = f"General {case_type} law"
    validated["priority_areas"] = priority_areas

    # Validate available documents
    available_docs = available_docs.strip()
    if not available_docs:
        available_docs = "Initial consultation notes"
    validated["available_docs"] = available_docs

    # Validate urgency
    if not isinstance(urgency, int) or urgency < 1 or urgency > 4:
        raise ValueError("Urgency level must be between 1 and 4")
    
    urgency_levels = {
        1: "Low Priority - General Research",
        2: "Medium Priority - Court Date 30+ Days",
        3: "High Priority - Court Date 2-4 Weeks",
        4: "Critical Priority - Court Date Within Days"
    }
    validated["urgency_level"] = urgency_levels[urgency]
    validated["urgency_score"] = urgency

    # Set research date
    research_date = datetime.now()
    validated["research_date"] = research_date.strftime("%B %d, %Y")
    validated["timestamp"] = research_date.strftime("%Y%m%d_%H%M%S")

    return validated


def create_output_directory(base_dir: str = "legal_output"):
    """Create output directory for legal documents."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_dir = Path(base_dir) / f"case_research_{timestamp}"
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Create subdirectories for different types of outputs
    subdirs = [
        "case_research",
        "legal_analysis", 
        "documents",
        "arguments",
        "compliance"
    ]
    
    for subdir in subdirs:
        (output_dir / subdir).mkdir(exist_ok=True)
    
    return str(output_dir)


def format_case_reference(case_title: str, year: int = None) -> str:
    """Format case reference in standard legal citation format."""
    if year is None:
        year = datetime.now().year
    
    # Clean up case title
    case_title = case_title.strip()
    # Replace spaces and special characters for file naming
    clean_title = re.sub(r'[^a-zA-Z0-9\s]', '', case_title)
    clean_title = re.sub(r'\s+', '_', clean_title)
    
    return f"{clean_title}_{year}"


def validate_jurisdiction(jurisdiction: str) -> tuple:
    """Validate and categorize jurisdiction."""
    jurisdiction = jurisdiction.strip().lower()
    
    # Federal jurisdictions
    federal_keywords = ['federal', 'supreme court', 'circuit', 'district court']
    if any(keyword in jurisdiction for keyword in federal_keywords):
        return ("federal", jurisdiction.title())
    
    # State jurisdictions - major states
    states = [
        'california', 'new york', 'texas', 'florida', 'illinois', 'pennsylvania',
        'ohio', 'georgia', 'north carolina', 'michigan', 'new jersey', 'virginia',
        'washington', 'arizona', 'massachusetts', 'tennessee', 'indiana', 'missouri',
        'maryland', 'wisconsin', 'colorado', 'minnesota', 'south carolina', 'alabama'
    ]
    
    for state in states:
        if state in jurisdiction:
            return ("state", state.title())
    
    # Default to state if not clearly federal
    return ("state", jurisdiction.title())


def create_legal_template(template_type: str) -> str:
    """Create templates for different legal document types."""
    templates = {
        "case_brief": """
# CASE BRIEF: {case_title}

## Case Information
- **Client:** {client_name}
- **Case Type:** {case_type}
- **Jurisdiction:** {jurisdiction}
- **Date:** {research_date}
- **Urgency:** {urgency_level}

## Case Summary
{case_description}

## Key Legal Issues
[To be filled by agents]

## Relevant Facts
[To be filled by agents]

## Applicable Law
[To be filled by agents]

## Analysis
[To be filled by agents]

## Recommendations
[To be filled by agents]

## Next Steps
[To be filled by agents]
""",

        "argument_structure": """
# LEGAL ARGUMENT STRUCTURE

## I. Statement of the Case
[Brief overview]

## II. Statement of Facts
[Relevant facts]

## III. Legal Issues Presented
[Questions of law]

## IV. Argument
### A. [Primary Argument]
### B. [Secondary Argument]
### C. [Alternative Argument]

## V. Conclusion
[Relief sought]

## VI. Supporting Citations
[Case law and statutes]
""",

        "compliance_checklist": """
# COMPLIANCE CHECKLIST

## Ethical Considerations
- [ ] Client confidentiality maintained
- [ ] No conflicts of interest
- [ ] Professional conduct rules followed

## Legal Requirements
- [ ] Statute of limitations check
- [ ] Proper jurisdiction verified
- [ ] Required notices given

## Documentation
- [ ] All sources cited properly
- [ ] Facts verified
- [ ] Legal research current
"""
    }
    
    return templates.get(template_type, "Template not found")


def extract_legal_citations(text: str) -> list:
    """Extract legal citations from text using regex patterns."""
    citation_patterns = [
        r'\d+\s+[A-Z][a-zA-Z\.]*\s+\d+',  # Basic citation pattern
        r'[A-Z][a-zA-Z\s]*v\.\s*[A-Z][a-zA-Z\s]*,\s*\d+\s+[A-Z][a-zA-Z\.]*\s+\d+',  # Case citations
        r'\d+\s+U\.S\.C\.\s*§\s*\d+',  # USC citations
        r'\d+\s+C\.F\.R\.\s*§\s*\d+',  # CFR citations
    ]
    
    citations = []
    for pattern in citation_patterns:
        matches = re.findall(pattern, text)
        citations.extend(matches)
    
    return list(set(citations))  # Remove duplicates


def format_legal_document(content: str, doc_type: str = "brief") -> str:
    """Format legal document with proper structure and styling."""
    formatted = f"""
{'='*80}
LEGAL DOCUMENT - {doc_type.upper()}
Generated: {datetime.now().strftime('%B %d, %Y at %I:%M %p')}
{'='*80}

{content}

{'='*80}
END OF DOCUMENT
{'='*80}

DISCLAIMER: This document is generated by AI for research purposes only.
It does not constitute legal advice. Consult with a qualified attorney.
"""
    return formatted