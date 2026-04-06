"""
Grant Application Generator
Uses proposal strategist methodology from agency-agents + web research
to generate compelling grant applications for AI funding opportunities.

Usage: python grant_application_generator.py <grant_name> <project_description>
"""
import sys
import json

PROPOSAL_FRAMEWORK = """
## Grant Application: {grant_name}

### 1. EXECUTIVE SUMMARY
Mirror the funder's mission → Introduce the problem → Present your thesis → Offer proof → Close with impact

### 2. PROBLEM STATEMENT
- What specific challenge does this project address?
- Who is affected and how (quantified)?
- What is the cost of inaction?

### 3. PROPOSED SOLUTION
- AI-powered approach with clear methodology
- Technical architecture (high-level)
- Innovation beyond existing solutions

### 4. IMPLEMENTATION PLAN
- Phase 1 (Months 1-3): Research & Design
- Phase 2 (Months 4-8): Development & Testing
- Phase 3 (Months 9-12): Deployment & Evaluation

### 5. TEAM & CAPABILITIES
- Applicant: Fuseini Mohammed, Ghana-based AI developer
- Technical stack and tools
- Advisory/partnership network

### 6. BUDGET JUSTIFICATION
- Personnel costs
- Technology/infrastructure (including SureThing subscription)
- Travel/dissemination
- Overhead/contingency

### 7. IMPACT & SUSTAINABILITY
- Measurable outcomes (KPIs)
- Scalability plan beyond grant period
- Open-source/community contribution
- Alignment with SDGs

### 8. RESPONSIBLE AI FRAMEWORK
- Bias mitigation strategy
- Data governance and privacy
- Transparency and accountability
- Community engagement in design
"""

def generate_application(grant_name, project_desc):
    """Generate a grant application draft using LLM."""
    prompt = f"""You are a grant proposal strategist. Generate a compelling, detailed grant application.

GRANT: {grant_name}
PROJECT: {project_desc}
APPLICANT: Fuseini Mohammed, Ghana-based AI developer/entrepreneur
GOAL: Fund AI projects + SureThing subscription for autonomous AI agent operations

Use this framework:
{PROPOSAL_FRAMEWORK}

Write a COMPLETE, ready-to-submit application. Be specific, use data, quantify impact.
The proposal should demonstrate:
1. Deep understanding of the funder's priorities
2. Clear technical innovation
3. Measurable impact in Ghana/Africa
4. Sustainable business model beyond grant
5. Responsible AI practices

Output the full application in Markdown format."""

    result, error = invoke_llm(prompt)
    if error:
        print(f"Error: {error}", file=sys.stderr)
        return None
    return result

def main():
    if len(sys.argv) < 3:
        print("Usage: python grant_application_generator.py <grant_name> <project_description>")
        print("\nExample:")
        print('  python grant_application_generator.py "AI Grant (aigrant.com)" "AI-powered multilingual health advisory chatbot for rural Ghana"')
        sys.exit(1)
    
    grant_name = sys.argv[1]
    project_desc = " ".join(sys.argv[2:])
    
    print(f"Generating application for: {grant_name}")
    print(f"Project: {project_desc}")
    print("---")
    
    result = generate_application(grant_name, project_desc)
    if result:
        # Save to file
        safe_name = grant_name.lower().replace(" ", "-").replace("/", "-").replace("(", "").replace(")", "")
        output_path = f"output/grant-application-{safe_name}.md"
        with open(output_path, "w") as f:
            f.write(f"---\ntype: markdown\ntitle: \"Grant Application: {grant_name}\"\n---\n\n")
            f.write(result)
        print(f"\nApplication saved to: {output_path}")
        print(result)

if __name__ == "__main__":
    main()
