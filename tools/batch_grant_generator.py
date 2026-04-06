"""
Batch grant application generator for all open 2026 grants.
Uses quadrant framework for industry targeting.
"""
import sys, os

GRANTS = [
    {
        "name": "THRIVE Global Impact Challenge 2026",
        "amount": "Varies (investment + mentorship + Silicon Valley pitch)",
        "deadline": "May 15, 2026",
        "portal": "https://thriveagrifood.com/thrive-global-impact-challenge-2026/",
        "project": "SankofaAI AgriTech: AI-powered precision agriculture advisory for smallholder farmers in Ghana. Uses satellite imagery + soil sensors + weather data fusion to deliver yield predictions, optimal planting schedules, and real-time pest/disease alerts via WhatsApp in Twi, Dagbani, and Hausa. Integrates SureThing AI agents for autonomous crop monitoring and proactive farmer engagement. Targets the $50B+ commodity agriculture market where precision ag adoption is years behind the marketing hype.",
        "quadrant": "Cash-Rich/Tech-Stupid (Agriculture/Agribusiness)",
        "fit_notes": "THRIVE explicitly targets agrifood AI innovation. Strong fit for Ghana-based precision ag with clear commercialization path via cooperative subscriptions."
    },
    {
        "name": "State Department FAIIA (DFOP0017898)",
        "amount": "Up to $4,000,000 cooperative agreement",
        "deadline": "May 11, 2026",
        "portal": "https://www.grants.gov (DFOP0017898)",
        "project": "West Africa AI Governance & Adoption Initiative: Building institutional capacity for responsible AI deployment across West African governments and civil society. Deliverables include: (1) AI governance training program for 5 West African government agencies, (2) Open-source AI toolkit for policy analysis in local languages, (3) Cross-border AI ethics framework aligned with AU and ECOWAS digital strategies, (4) SureThing-powered monitoring dashboard for tracking AI adoption metrics across partner institutions.",
        "quadrant": "Tech-Rich/Cash-Poor (Public Sector/International Development)",
        "fit_notes": "FAIIA focuses on reducing barriers to AI adoption internationally. Ghana-based applicant with direct institutional access is a strong differentiator. Cooperative agreement means State Dept involvement — frame as partnership, not just grant."
    },
    {
        "name": "Google for Startups Accelerator: Africa 2026",
        "amount": "Equity-free: mentorship + up to $350K cloud credits + TPU access",
        "deadline": "Rolling (current cohort April-June 2026)",
        "portal": "https://startup.google.com/programs/accelerator/africa/",
        "project": "SankofaAI Platform: End-to-end multilingual AI platform serving rural communities across West Africa. Built on Google Cloud (Vertex AI, Cloud TPU for model training), using Gemini for multilingual understanding in 3+ local languages. Revenue model: B2B2C SaaS for agricultural cooperatives ($5/farmer/season) and health NGOs ($2/beneficiary/month). Current traction: prototype serving pilot communities in Northern Ghana.",
        "quadrant": "Both quadrants — commercialization story + mission impact",
        "fit_notes": "Google Startups Africa wants AI-first companies building on Google Cloud. Frame as scalable SaaS with clear unit economics."
    },
    {
        "name": "Google Cloud for Startups Credits",
        "amount": "Up to $350,000 in Google Cloud credits (Scale AI Tier)",
        "deadline": "Rolling",
        "portal": "https://cloud.google.com/startup",
        "project": "SankofaAI requires GPU compute for fine-tuning multilingual LLMs on Twi, Dagbani, and Hausa datasets. Cloud TPU access for training, Vertex AI for inference, BigQuery for agricultural data analytics, and Cloud Run for API deployment. Current infrastructure costs projected at $15K/month for model training + $3K/month for inference serving.",
        "quadrant": "Infrastructure support",
        "fit_notes": "AI-first startup qualifies for Scale AI Tier ($350K). Must demonstrate active development and growth trajectory."
    },
    {
        "name": "Grants.gov AI Program (#361604)",
        "amount": "$8.5M program",
        "deadline": "May 27, 2026",
        "portal": "https://www.grants.gov/search-results-detail/361604",
        "project": "AI-Driven Public Health Intelligence Platform for Underserved Communities: Deploying autonomous AI agents to aggregate, analyze, and disseminate public health data across rural Ghana. The system uses NLP to process community health worker reports in local languages, computer vision for medical image triage, and predictive analytics for disease outbreak early warning. Directly addresses health equity gaps where the ratio of healthcare workers to population is 1:10,000+ in rural areas.",
        "quadrant": "Tech-Rich/Cash-Poor (Public Health)",
        "fit_notes": "Federal health AI program with explicit equity focus. Ghana pilot as proof-of-concept for broader developing-world deployment."
    },
    {
        "name": "HHS/NIH SBIR Phase I 2026",
        "amount": "Up to $305,000 Phase I",
        "deadline": "September 5, 2026",
        "portal": "https://seed.nih.gov/small-business-funding",
        "project": "AI-Powered Multilingual Digital Health Triage System (SankofaHealth): An SBIR Phase I project to develop and validate an AI system that provides real-time health triage in low-resource African languages via SMS/WhatsApp. The system uses fine-tuned LLMs to understand symptom descriptions in Twi, Dagbani, and Hausa, applies clinical decision support algorithms, and routes patients to appropriate care levels. Phase I deliverables: (1) Curated clinical NLP dataset in 3 languages, (2) Validated triage model with >85% sensitivity, (3) IRB-approved pilot protocol for 500 users in Northern Ghana.",
        "quadrant": "Tech-Rich/Cash-Poor (Healthcare AI)",
        "fit_notes": "NIH SBIR has strong AI-in-healthcare track. Multilingual digital health for underserved populations is highly competitive for impact-focused reviewers. Requires US-based small business entity — may need US incorporation or partnership."
    },
    {
        "name": "DOE SBIR Phase II Release 2",
        "amount": "Varies",
        "deadline": "April 21, 2026",
        "portal": "https://science.osti.gov/sbir/Funding-Opportunities/FY-2026",
        "project": "AI-Optimized Renewable Energy Microgrid Management for Off-Grid Communities: Using reinforcement learning to optimize solar microgrid energy distribution in rural Ghana where grid connection is absent. The AI system predicts demand patterns, manages battery storage, and autonomously balances loads across community assets (health clinics, schools, irrigation pumps). Reduces energy waste by 30% and extends battery life by 40%.",
        "quadrant": "Cash-Rich/Tech-Stupid meets Tech-Rich/Cash-Poor (Clean Energy)",
        "fit_notes": "DOE SBIR has strong AI track for energy optimization. Phase II requires prior Phase I — check if direct-to-Phase II is available. Alternative: frame as DOE-aligned research proposal."
    }
]

def generate_one(grant):
    prompt = f"""You are an expert grant proposal strategist. Write a COMPLETE, detailed, ready-to-submit grant application.

GRANT: {grant['name']}
FUNDING: {grant['amount']}
DEADLINE: {grant['deadline']}
PORTAL: {grant['portal']}
QUADRANT: {grant['quadrant']}
FIT NOTES: {grant['fit_notes']}

PROJECT DESCRIPTION:
{grant['project']}

APPLICANT: Fuseini Mohammed, Ghana-based AI developer and entrepreneur
LOCATION: Ghana, West Africa
CONTACT: mofuseini.wrld@gmail.com
GITHUB: github.com/mofuseiniwrld-svg

Write a compelling, specific, data-driven application that:
1. Mirrors the funder's exact priorities and language
2. Uses the Win Theme methodology (3-5 win themes woven throughout)
3. Includes specific KPIs, timelines, and budget breakdowns
4. Demonstrates clear market opportunity with quantified data
5. Shows sustainability beyond the grant period
6. Addresses responsible AI and bias mitigation
7. Includes team capabilities and partnership strategy

Structure:
- Executive Summary (1 page max)
- Problem Statement (quantified)
- Proposed Solution (technical detail)
- Innovation & Differentiation
- Implementation Plan (phased timeline)
- Team & Capabilities
- Budget Justification
- Impact Metrics & Sustainability
- Responsible AI Framework

Output in Markdown. Be thorough — this should be submission-ready."""

    result, error = invoke_llm(prompt)
    if error:
        print(f"  ERROR generating {grant['name']}: {error}")
        return None
    return result

def main():
    os.makedirs("output/applications", exist_ok=True)
    
    results = []
    for i, grant in enumerate(GRANTS):
        print(f"\n[{i+1}/{len(GRANTS)}] Generating: {grant['name']} (deadline: {grant['deadline']})")
        
        content = generate_one(grant)
        if content:
            safe_name = grant['name'].lower().replace(" ", "-").replace("/", "-").replace("(", "").replace(")", "").replace("#", "").replace(":", "").replace(",", "")[:60]
            filepath = f"output/applications/{safe_name}.md"
            with open(filepath, "w") as f:
                f.write(f"---\ntype: markdown\ntitle: \"{grant['name']}\"\ndeadline: \"{grant['deadline']}\"\namount: \"{grant['amount']}\"\nportal: \"{grant['portal']}\"\nstatus: draft\n---\n\n")
                f.write(content)
            
            results.append({
                "name": grant['name'],
                "deadline": grant['deadline'],
                "amount": grant['amount'],
                "portal": grant['portal'],
                "file": filepath,
                "status": "draft_generated"
            })
            print(f"  ✅ Saved to {filepath}")
        else:
            results.append({
                "name": grant['name'],
                "deadline": grant['deadline'],
                "status": "generation_failed"
            })
    
    # Write summary
    print(f"\n{'='*60}")
    print(f"BATCH COMPLETE: {len([r for r in results if r['status'] == 'draft_generated'])}/{len(GRANTS)} applications generated")
    for r in results:
        status = "✅" if r['status'] == 'draft_generated' else "❌"
        print(f"  {status} {r['name']} — {r.get('deadline', 'N/A')}")

if __name__ == "__main__":
    main()
