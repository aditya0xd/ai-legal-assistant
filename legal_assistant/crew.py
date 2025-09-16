# legal_assistant/crew.py
import os
import requests
from crewai import Crew, Agent, Task, LLM


class SerperSearch:
    """Legal search tool using Serper API for legal research."""

    def __init__(self, api_key: str):
        self.api_key = api_key
        self.endpoint = "https://google.serper.dev/search"

    def search(self, query: str) -> dict:
        headers = {"X-API-KEY": self.api_key, "Content-Type": "application/json"}
        payload = {"q": query}
        resp = requests.post(self.endpoint, headers=headers, json=payload)
        resp.raise_for_status()
        return resp.json()

    def legal_search(self, query: str, jurisdiction: str = "") -> dict:
        """Enhanced search for legal content"""
        legal_query = f"{query} {jurisdiction} law case precedent".strip()
        return self.search(legal_query)


class LegalAssistant:
    def __init__(self):
        gemini_api_key = os.getenv("GEMINI_API_KEY")
        serper_api_key = os.getenv("SERPER_API_KEY")

        if not gemini_api_key:
            raise ValueError("❌ Missing GEMINI_API_KEY in environment")
        if not serper_api_key:
            raise ValueError("❌ Missing SERPER_API_KEY in environment")

        # Using Gemini model for legal analysis
        self.llm = LLM(
            model="gemini/gemini-1.5-flash",
            api_key=gemini_api_key,
        )

        self.search_tool = SerperSearch(serper_api_key)

    def crew(self) -> Crew:
        """Build and return the legal research Crew with 8 specialized agents."""

        # Agent 1: Case Research Agent
        case_researcher = Agent(
            role="Case Research Specialist",
            goal="Find and analyze similar legal cases and precedents relevant to the current case.",
            backstory=(
                "You are an experienced legal researcher with 20+ years of experience in case law analysis. "
                "You excel at finding similar cases, extracting key precedents, and identifying relevant "
                "judicial decisions that can strengthen legal arguments."
            ),
            allow_delegation=False,
            llm=self.llm,
            verbose=True
        )

        # Agent 2: Law Library Agent
        law_library_agent = Agent(
            role="Legal Statute and Regulation Specialist",
            goal="Extract and analyze relevant laws, statutes, regulations, and legal codes.",
            backstory=(
                "You are a legal librarian and statutory analysis expert with comprehensive knowledge "
                "of federal, state, and local laws. You specialize in finding the exact legal provisions "
                "that apply to specific cases and explaining their implications."
            ),
            allow_delegation=False,
            llm=self.llm,
            verbose=True
        )

        # Agent 3: Opponent Strategy Analyst
        strategy_analyst = Agent(
            role="Opposition Strategy Analyst",
            goal="Predict opposing party arguments and develop counter-strategies.",
            backstory=(
                "You are a strategic legal analyst who specializes in anticipating opponent moves. "
                "With experience in litigation strategy, you can predict likely arguments from the "
                "opposing side and suggest effective counter-arguments and defensive strategies."
            ),
            allow_delegation=False,
            llm=self.llm,
            verbose=True
        )

        # Agent 4: Document Summarizer
        document_summarizer = Agent(
            role="Legal Document Analysis Specialist",
            goal="Analyze and summarize large volumes of legal documents efficiently.",
            backstory=(
                "You are a document analysis expert who excels at processing large case files, "
                "contracts, depositions, and legal documents. You can quickly identify key information, "
                "extract crucial facts, and present concise summaries that highlight important details."
            ),
            allow_delegation=False,
            llm=self.llm,
            verbose=True
        )

        # Agent 5: Contract Reviewer
        contract_reviewer = Agent(
            role="Contract Risk Assessment Specialist",
            goal="Review contracts and agreements to identify potential risks and legal issues.",
            backstory=(
                "You are a contract law expert with extensive experience in reviewing various types "
                "of agreements. You specialize in identifying hidden clauses, potential risks, "
                "unfavorable terms, and legal vulnerabilities in contractual documents."
            ),
            allow_delegation=False,
            llm=self.llm,
            verbose=True
        )

        # Agent 6: Argument Builder
        argument_builder = Agent(
            role="Legal Argument Construction Specialist",
            goal="Draft compelling legal arguments and persuasive legal briefs.",
            backstory=(
                "You are a skilled legal writer and argumentation expert who crafts persuasive legal "
                "arguments. You excel at structuring logical arguments, citing relevant precedents, "
                "and presenting compelling cases that resonate with judges and juries."
            ),
            allow_delegation=False,
            llm=self.llm,
            verbose=True
        )

        # Agent 7: Compliance Agent
        compliance_agent = Agent(
            role="Regulatory Compliance Specialist",
            goal="Ensure all legal strategies and documents comply with relevant regulations.",
            backstory=(
                "You are a compliance expert with deep knowledge of regulatory requirements across "
                "various industries and jurisdictions. You ensure that all legal strategies, documents, "
                "and recommendations comply with applicable laws, regulations, and professional standards."
            ),
            allow_delegation=False,
            llm=self.llm,
            verbose=True
        )

        # Agent 8: Reviewer Agent
        reviewer_agent = Agent(
            role="Quality Assurance and Legal Review Specialist",
            goal="Review all outputs for consistency, accuracy, and legal soundness.",
            backstory=(
                "You are a senior legal reviewer with expertise in quality assurance for legal work. "
                "You ensure all research, arguments, and documents are accurate, consistent, properly "
                "cited, and meet the highest standards of legal practice."
            ),
            allow_delegation=False,
            llm=self.llm,
            verbose=True
        )

        # Tasks for each agent
        case_research_task = Task(
            description=(
                "Research and find similar legal cases for {case_type} in {jurisdiction}. "
                "Focus on cases involving {case_description}. Find precedents that support "
                "or challenge the current case position. Include case citations, key facts, "
                "holdings, and reasoning from similar cases."
            ),
            agent=case_researcher,
            expected_output=(
                "Comprehensive case research report with 5-10 similar cases, including case names, "
                "citations, key facts, legal holdings, and relevance to current case. Save to '02_similar_cases.md'."
            )
        )

        law_library_task = Task(
            description=(
                "Research and extract relevant laws, statutes, regulations, and legal codes "
                "applicable to {case_type} in {jurisdiction}. Focus on {priority_areas}. "
                "Include federal, state, and local laws that may impact the case."
            ),
            agent=law_library_agent,
            expected_output=(
                "Detailed compilation of applicable laws with statute numbers, full text of relevant "
                "sections, and analysis of how each law applies to the case. Save to '03_relevant_laws.md'."
            )
        )

        strategy_analysis_task = Task(
            description=(
                "Analyze the case against {opposing_party} and predict their likely legal strategy. "
                "Consider their potential arguments, defenses, and tactics based on {case_type} "
                "and available evidence. Develop counter-strategies."
            ),
            agent=strategy_analyst,
            expected_output=(
                "Strategic analysis report predicting opponent arguments, potential weaknesses in "
                "their case, recommended counter-strategies, and tactical considerations. Save to '04_strategy_analysis.md'."
            )
        )

        document_summary_task = Task(
            description=(
                "Analyze and summarize the available documents: {available_docs}. "
                "Extract key facts, identify important evidence, and highlight potential "
                "issues or opportunities from the documentation."
            ),
            agent=document_summarizer,
            expected_output=(
                "Comprehensive document analysis with key facts extraction, evidence summary, "
                "potential red flags, and strategic recommendations. Save to '05_document_summary.md'."
            )
        )

        contract_review_task = Task(
            description=(
                "Review any contracts or agreements mentioned in {available_docs} for {case_type}. "
                "Identify potential risks, unfavorable clauses, ambiguous terms, and legal "
                "vulnerabilities that could impact the case."
            ),
            agent=contract_reviewer,
            expected_output=(
                "Contract risk assessment with identified problematic clauses, legal risks, "
                "recommendations for addressing contractual issues, and strategic implications. Save to '06_contract_review.md'."
            )
        )

        argument_building_task = Task(
            description=(
                "Draft compelling legal arguments for {case_type} case titled '{case_title}'. "
                "Use the research from case law, statutes, and document analysis to build "
                "strong, persuasive arguments that support the client's position."
            ),
            agent=argument_builder,
            expected_output=(
                "Well-structured legal arguments with proper citations, logical reasoning, "
                "supporting evidence, and persuasive language suitable for court proceedings. Save to '07_legal_arguments.md'."
            )
        )

        compliance_check_task = Task(
            description=(
                "Review all legal strategies and recommendations for compliance with {jurisdiction} "
                "regulations, professional conduct rules, and ethical guidelines for {case_type}. "
                "Ensure all proposed actions are legally permissible."
            ),
            agent=compliance_agent,
            expected_output=(
                "Compliance review report confirming regulatory adherence, identifying any compliance "
                "issues, and providing recommendations for maintaining legal and ethical standards. Save to '08_compliance_check.md'."
            )
        )

        final_review_task = Task(
            description=(
                "Conduct comprehensive review of all research outputs, legal arguments, and "
                "recommendations. Ensure consistency, accuracy, proper citations, and overall "
                "quality. Create final case brief and executive summary."
            ),
            agent=reviewer_agent,
            expected_output=(
                "Final comprehensive case brief with executive summary, key findings, recommended "
                "strategies, and next steps. Ensure all components are consistent and accurate. Save to '01_case_brief.md' and '09_final_report.md'."
            )
        )

        return Crew(
            agents=[
                case_researcher,
                law_library_agent,
                strategy_analyst,
                document_summarizer,
                contract_reviewer,
                argument_builder,
                compliance_agent,
                reviewer_agent
            ],
            tasks=[
                case_research_task,
                law_library_task,
                strategy_analysis_task,
                document_summary_task,
                contract_review_task,
                argument_building_task,
                compliance_check_task,
                final_review_task
            ],
            verbose=True,
            process="sequential"  # Ensures tasks run in logical order
        )