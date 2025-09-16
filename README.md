# 🏛️ AI Legal Assistant

A comprehensive AI-powered legal research and case preparation system built with CrewAI, featuring 8 specialized AI agents for automated legal analysis.

## ⚠️ **IMPORTANT LEGAL DISCLAIMER**

**This AI Legal Assistant is for research and educational purposes only. It does not constitute legal advice, create an attorney-client relationship, or replace professional legal counsel. Always consult with a qualified attorney for actual legal matters.**

## 🎯 Overview

The AI Legal Assistant automates complex legal research tasks using 8 specialized AI agents that work together to provide comprehensive case analysis:

1. **Case Research Agent** → Finds similar cases and precedents
2. **Law Library Agent** → Extracts relevant laws & statutes
3. **Opponent Strategy Analyst** → Predicts counterarguments
4. **Document Summarizer** → Analyzes case documents
5. **Contract Reviewer** → Identifies contract risks
6. **Argument Builder** → Drafts legal arguments
7. **Compliance Agent** → Ensures regulatory compliance
8. **Reviewer Agent** → Quality assurance & final review

## 🚀 Features

- **Comprehensive Case Research**: Automated precedent analysis and case law research
- **Legal Document Analysis**: Smart processing of contracts, agreements, and case files
- **Strategic Analysis**: Prediction of opponent strategies and counter-arguments
- **Argument Generation**: Professional legal brief and argument drafting
- **Compliance Checking**: Regulatory and ethical compliance verification
- **Multi-Jurisdictional**: Support for federal, state, and local jurisdictions
- **Professional Output**: Court-ready legal documents and research memoranda

## 📋 Requirements

### System Requirements

- Python 3.8 or higher
- Internet connection for legal research
- 4GB+ RAM recommended for large document processing

### API Keys Required

- **Google Gemini API Key**: For AI language processing
- **Serper API Key**: For web-based legal research

## 🔧 Installation

1. **Clone or download the project files**

   ```bash
   mkdir ai-legal-assistant
   cd ai-legal-assistant
   ```

2. **Install Python dependencies**

   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**

   ```bash
   # Copy the environment template
   cp .env.example .env

   # Edit .env with your API keys
   nano .env
   ```

4. **Configure API Keys**

   Get your **Gemini API Key**:

   - Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
   - Create an account and generate an API key
   - Add to `.env` file: `GEMINI_API_KEY=your_actual_key_here`

   Get your **Serper API Key**:

   - Visit [Serper.dev](https://serper.dev/dashboard)
   - Sign up and get your API key
   - Add to `.env` file: `SERPER_API_KEY=your_actual_key_here`

## 🎮 Usage

### Basic Usage

1. **Run the Legal Assistant**

   ```bash
   python main.py
   ```

2. **Provide Case Information**

   - Case title and type
   - Jurisdiction (Federal, State, Local)
   - Case description and key facts
   - Available documents
   - Priority legal areas
   - Urgency level

3. **Review Generated Reports**
   The system generates comprehensive legal research in `legal_output/` folder:
   - `01_case_brief.md` - Executive case summary
   - `02_similar_cases.md` - Precedent analysis
   - `03_relevant_laws.md` - Applicable statutes
   - `04_strategy_analysis.md` - Opponent strategy predictions
   - `05_document_summary.md` - Document analysis
   - `06_contract_review.md` - Contract risk assessment
   - `07_legal_arguments.md` - Drafted legal arguments
   - `08_compliance_check.md` - Compliance verification
   - `09_final_report.md` - Comprehensive summary

### Example Use Cases

**Contract Dispute**

- Case Type: "Contract Breach"
- Jurisdiction: "California"
- Documents: "Service agreement, email correspondence, payment records"
- Priority Areas: "Contract law, breach of contract, damages"

**Personal Injury**

- Case Type: "Personal Injury"
- Jurisdiction: "Federal"
- Documents: "Medical records, accident reports, insurance policies"
- Priority Areas: "Tort law, negligence, personal injury damages"

**Employment Law**

- Case Type: "Employment Discrimination"
- Jurisdiction: "New York"
- Documents: "Employment contract, HR records, witness statements"
- Priority Areas: "Employment law, discrimination, wrongful termination"

## 📁 Project Structure

```
ai-legal-assistant/
│
├── main.py                    # Main application entry point
├── requirements.txt           # Python dependencies
├── .env.example              # Environment template
├── README.md                 # This documentation
│
├── legal_assistant/          # Core legal assistant package
│   ├── __init__.py
│   ├── crew.py              # AI agents and crew configuration
│   └── utils.py             # Utility functions
│
├── agents.yaml              # Agent definitions and roles
├── tasks.yaml               # Task specifications
│
└── legal_output/            # Generated legal documents
    ├── case_research/
    ├── legal_analysis/
    ├── documents/
    ├── arguments/
    └── compliance/
```

## 🔍 How It Works

### AI Agent Workflow

1. **Information Gathering**: Collects case details and requirements
2. **Parallel Research**: 8 AI agents work simultaneously on different aspects:

   - **Case Research**: Searches legal databases for similar cases
   - **Legal Research**: Identifies applicable laws and regulations
   - **Strategic Analysis**: Analyzes opponent positioning
   - **Document Processing**: Reviews and summarizes case files
   - **Contract Analysis**: Identifies risks in agreements
   - **Argument Development**: Builds persuasive legal arguments
   - **Compliance Review**: Ensures regulatory adherence
   - **Quality Assurance**: Reviews all outputs for accuracy

3. **Integration & Synthesis**: Combines all research into comprehensive reports
4. **Output Generation**: Creates professional legal documents

### Key Technologies

- **CrewAI**: Multi-agent orchestration framework
- **Google Gemini**: Advanced language model for legal analysis
- **Serper API**: Web search for legal research
- **Python**: Core application development
- **Markdown**: Professional document formatting

## ⚖️ Legal and Ethical Considerations

### Compliance Features

- **Confidentiality Protection**: Client information security
- **Ethical Guidelines**: Professional conduct compliance
- **Citation Accuracy**: Proper legal citation formatting
- **Jurisdiction Validation**: Appropriate legal authority verification

### Limitations

- **No Legal Advice**: Research tool only, not legal counsel
- **Human Review Required**: All outputs need attorney verification
- **Jurisdictional Limitations**: May not cover all local laws
- **Currency of Law**: Legal changes may not be immediately reflected

## 🔧 Customization

### Adding New Agent Types

1. Define agent in `legal_assistant/crew.py`
2. Add corresponding task configuration
3. Update workflow in main application

### Modifying Output Formats

- Edit templates in `legal_assistant/utils.py`
- Customize document structure and styling
- Add new output formats (PDF, Word, etc.)

### Extending Research Capabilities

- Add new legal databases and APIs
- Implement specialized legal research tools
- Enhance document processing capabilities

## 🐛 Troubleshooting

### Common Issues

**API Key Errors**

```
❌ Missing GEMINI_API_KEY in environment
```

- Solution: Verify API keys are correctly set in `.env` file

**Research Timeout**

```
❌ Error during legal research: timeout
```

- Solution: Check internet connection and API service status

**Document Processing Errors**

```
❌ Error processing documents
```

- Solution: Ensure document formats are supported (PDF, DOCX, TXT)

### Performance Optimization

- Use specific case types for faster research
- Limit document size for processing efficiency
- Adjust research depth based on urgency

## 📞 Support

For technical issues:

1. Check this README for common solutions
2. Verify API key configuration
3. Review error logs for specific issues
4. Ensure all dependencies are properly installed

## 📄 License

This project is for educational and research purposes. Users are responsible for ensuring compliance with local laws and professional conduct rules.

---

**Remember**: This AI Legal Assistant is a research tool to support legal professionals, not replace them. Always seek qualified legal counsel for actual legal matters.
