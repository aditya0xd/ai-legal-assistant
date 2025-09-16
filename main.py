#!/usr/bin/env python3
"""
AI Legal Assistant with CrewAI
A comprehensive AI-powered legal research and case preparation system
"""

import os
import sys
from datetime import datetime
from dotenv import load_dotenv
import asyncio
from pathlib import Path

# Add the project directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from legal_assistant.crew import LegalAssistant
from legal_assistant.utils import validate_inputs, create_output_directory, format_case_reference

dotenv_path = os.path.join(os.path.dirname(__file__), ".env")
load_dotenv(dotenv_path=dotenv_path)

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
SERPER_API_KEY = os.getenv("SERPER_API_KEY")

def print_banner():
    """Print application banner"""
    banner = """
    ╔══════════════════════════════════════════════════════════════╗
    ║                    ⚖️  AI LEGAL ASSISTANT ⚖️                   ║
    ║              Automated Legal Research & Case Prep             ║
    ╚══════════════════════════════════════════════════════════════╝
    """
    print(banner)


def get_user_inputs():
    """Collect and validate user inputs for legal case"""
    print("\n📋 Please provide your legal case details:\n")

    try:
        # Get case information
        case_title = input("📝 Enter case title/name: ").strip()
        case_type = input("⚖️  Enter case type (e.g., Contract Dispute, Personal Injury, Criminal Defense): ").strip()
        
        # Get jurisdiction
        jurisdiction = input("🏛️  Enter jurisdiction (e.g., California, Federal, New York): ").strip()
        
        # Get case description
        print("\n📄 Case Description:")
        case_description = input("   Provide a brief description of the case: ").strip()
        
        # Get client information
        client_name = input("👤 Client name (or 'Confidential'): ").strip()
        
        # Get opposing party
        opposing_party = input("🏢 Opposing party (if known): ").strip() or "Unknown"
        
        # Get priority areas
        print("\n🎯 Priority Research Areas:")
        print("   Examples: contract law, tort law, employment law, criminal law, constitutional law")
        priority_areas = input("   What are the key legal areas to focus on?: ").strip()
        
        # Get documents available
        print("\n📁 Available Documents:")
        print("   Examples: contracts, emails, police reports, medical records, financial statements")
        available_docs = input("   What documents do you have for review?: ").strip()
        
        # Get urgency level
        print("\n⏰ Case Urgency:")
        print("   1. Low - General research needed")
        print("   2. Medium - Court date in 30+ days") 
        print("   3. High - Court date in 2-4 weeks")
        print("   4. Critical - Court date within days")
        urgency = int(input("   Select urgency level (1-4): ").strip())
        
        # Validate inputs
        validated_inputs = validate_inputs(
            case_title,
            case_type,
            jurisdiction,
            case_description,
            client_name,
            opposing_party,
            priority_areas,
            available_docs,
            urgency
        )

        # Display summary for confirmation
        print("\n" + "=" * 70)
        print("📋 CASE SUMMARY:")
        print(f"   📝 Case Title: {validated_inputs['case_title']}")
        print(f"   ⚖️  Case Type: {validated_inputs['case_type']}")
        print(f"   🏛️  Jurisdiction: {validated_inputs['jurisdiction']}")
        print(f"   👤 Client: {validated_inputs['client_name']}")
        print(f"   🏢 Opposing Party: {validated_inputs['opposing_party']}")
        print(f"   🎯 Priority Areas: {validated_inputs['priority_areas']}")
        print(f"   📁 Documents: {validated_inputs['available_docs']}")
        print(f"   ⏰ Urgency: {validated_inputs['urgency_level']}")
        print(f"   📆 Research Date: {validated_inputs['research_date']}")
        print("=" * 70)

        confirm = input("\n✅ Is this information correct? (y/n): ").lower().strip()
        if confirm != "y":
            print("❌ Please restart and enter the correct information.")
            return None

        return validated_inputs

    except ValueError as e:
        print(f"❌ Error: {e}")
        print("🔄 Please restart and enter valid information.")
        return None
    except KeyboardInterrupt:
        print("\n\n👋 Legal research cancelled.")
        return None


def check_environment():
    """Check if required environment variables are set"""
    missing_vars = []

    if not GEMINI_API_KEY or GEMINI_API_KEY == "your_gemini_api_key_here":
        missing_vars.append("GEMINI_API_KEY")

    if not SERPER_API_KEY or SERPER_API_KEY == "your_serper_api_key_here":
        missing_vars.append("SERPER_API_KEY")

    if missing_vars:
        print("❌ Missing required environment variables:")
        for var in missing_vars:
            print(f"   - {var}")
        print("\n🔧 Please update your .env file with valid API keys.")
        return False

    return True


def run_legal_research():
    """Main function to run the legal research crew"""
    try:
        print("🚀 Starting legal research process...")
        print("⏳ This may take several minutes as our AI agents conduct comprehensive legal research...\n")

        # Get user inputs
        validated_inputs = get_user_inputs()
        if not validated_inputs:
            return False

        # Create output directory
        create_output_directory()

        # Initialize and run the crew
        print("🤖 Initializing AI legal research agents...")
        legal_assistant = LegalAssistant()

        print("📊 Running comprehensive legal analysis...")
        result = legal_assistant.crew().kickoff(inputs=validated_inputs)

        print("\n🎉 Legal research completed successfully!")
        print("📁 Check the 'legal_output' folder for detailed reports:")
        print("   📋 01_case_brief.md - Comprehensive case brief")
        print("   🔍 02_similar_cases.md - Similar case precedents")
        print("   📚 03_relevant_laws.md - Applicable laws and statutes")
        print("   🎯 04_strategy_analysis.md - Opponent strategy predictions")
        print("   📄 05_document_summary.md - Document analysis summary")
        print("   📝 06_contract_review.md - Contract risk analysis")
        print("   💼 07_legal_arguments.md - Drafted legal arguments")
        print("   ✅ 08_compliance_check.md - Regulatory compliance review")
        print("   📊 09_final_report.md - Executive summary and recommendations")

        return True

    except Exception as e:
        print(f"❌ Error during legal research: {e}")
        print("🔄 Please try again or check your inputs.")
        return False


def main():
    """Main application entry point"""
    print_banner()
    
    print("⚠️  IMPORTANT LEGAL DISCLAIMER:")
    print("   This AI Legal Assistant is for research purposes only.")
    print("   It does not constitute legal advice or replace professional legal counsel.")
    print("   Always consult with a qualified attorney for legal matters.\n")

    disclaimer_agree = input("Do you understand and agree to these terms? (y/n): ").lower().strip()
    if disclaimer_agree != "y":
        print("❌ You must agree to the disclaimer to proceed.")
        return

    # Check environment setup
    if not check_environment():
        return

    # Run legal research
    if run_legal_research():
        print(f"\n🏛️  Remember: This research is preliminary and should be reviewed by a licensed attorney.")
        print("📞 Consider scheduling a consultation with qualified legal counsel.")

    print(f"\n⚖️  Thank you for using AI Legal Assistant!")
    print("🔍 Professional legal research made accessible!")


if __name__ == "__main__":
    main()