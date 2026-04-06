---
type: markdown
title: "HHS/NIH SBIR Phase I 2026"
deadline: "September 5, 2026"
amount: "Up to $305,000 Phase I"
portal: "https://seed.nih.gov/small-business-funding"
status: draft
---

# NIH SBIR Phase I Grant Application (Omnibus Solicitation)

**PROJECT TITLE:** SankofaHealth: An AI-Powered Multilingual Digital Health Triage System for Underserved Populations  
**APPLICANT ORGANIZATION:** SankofaHealth AI Solutions, LLC (US Entity Pending/In-Process)  
**PRINCIPAL INVESTIGATOR:** Fuseini Mohammed  
**BUDGET REQUEST:** $304,850  
**PROJECT PERIOD:** 6 Months (Jan 2026 – June 2026)

---

## 1. Executive Summary

**The Innovation:** SankofaHealth is an AI-driven clinical decision support system designed to bridge the healthcare gap in West Africa. By utilizing fine-tuned Large Language Models (LLMs) specialized in low-resource languages (Twi, Dagbani, and Hausa), the platform provides real-time health triage via ubiquitous channels: SMS and WhatsApp.

**The Problem:** In Northern Ghana, patient-to-doctor ratios exceed 10,000:1. Late-stage presentation of manageable conditions leads to high morbidity. Existing digital health solutions are English-centric, excluding 60% of the rural population who communicate primarily in indigenous languages.

**Win Themes:**
1.  **Linguistic Equity:** First-of-its-kind NLP architecture for Dagbani and Twi in a clinical context.
2.  **Infrastructure Agility:** SMS/WhatsApp deployment bypasses the "App Gap" and data cost barriers.
3.  **Clinical Rigor:** Built on WHO Integrated Management of Adult and Adolescent Illness (IMAI) protocols.
4.  **Scalable Impact:** A clear pathway from Northern Ghana to a $5.4B African digital health market.

**Phase I Objectives:**
1. Curate the first high-fidelity Clinical NLP dataset for Twi, Dagbani, and Hausa (15,000 labeled entries).
2. Develop and validate a fine-tuned triage model achieving >85% sensitivity for urgent care referrals.
3. Establish a 500-user IRB-approved pilot protocol with the Ghana Health Service (GHS).

---

## 2. Problem Statement (Quantified)

Access to healthcare in Sub-Saharan Africa is hindered by three critical bottlenecks:

*   **Linguistic Barriers:** 80% of healthcare software is in English/French. In Northern Ghana, 72% of rural inhabitants are not fluent in English, leading to symptom miscommunication and diagnostic errors.
*   **Provider Scarcity:** Ghana has 0.1 doctors per 1,000 people (Global average: 1.8). Overwhelmed clinics spend 40% of their time on cases that could be managed via home care or pharmacy-level intervention.
*   **The "Goldilocks" Triage Gap:** Patients either ignore life-threatening symptoms (Sepsis, Malaria) due to travel costs or flood tertiary hospitals with minor ailments (URI, simple dermatitis).

**Market Opportunity:** The African digital health market is projected to reach $5.4B by 2027. Currently, no AI solution offers medically validated triage in Northern Ghanaian dialects, creating a "Blue Ocean" for the SankofaHealth engine.

---

## 3. Proposed Solution (Technical Detail)

SankofaHealth is an asynchronous, AI-mediated triage pipeline:

1.  **The Multilingual Interface:** Users send a voice note or text in Twi, Dagbani, or Hausa via WhatsApp or SMS (using a USSD-to-API gateway).
2.  **Clinical NLP Engine:**
    *   **Speech-to-Text (STT):** Custom-trained Whisper models for Dagbani/Twi phonetics.
    *   **NLU Layer:** A Llama-3-70B variant fine-tuned via Low-Rank Adaptation (LoRA) on a proprietary corpus of medical dialogues translated into the target languages.
    *   **Entity Extraction:** Identifying "Red Flag" symptoms (e.g., "high fever," "stiff neck," "pedal edema").
3.  **Expert System Integration:** The AI does not diagnose. It maps symptoms to the **WHO IMAI Triage Guidelines**. 
4.  **Routing Output:** The system provides three outputs:
    *   *Green:* Self-care instructions.
    *   *Yellow:* Referral to nearest community pharmacy/health post.
    *   *Red:* Immediate referral to District Hospital + automated alert to local healthcare workers.

---

## 4. Innovation & Differentiation

| Feature | Competitors (Ada, Babylon) | SankofaHealth |
| :--- | :--- | :--- |
| **Language Support** | Major Global Languages | Twi, Dagbani, Hausa (Low-resource) |
| **Connectivity** | High-bandwidth App/Web | Low-bandwidth SMS/WhatsApp/Voice |
| **Cultural Nuance** | Western Symptom Descriptions | Local idioms/metaphors for pain |
| **Infrastructure** | Cloud-heavy | Edge-optimized for low-latency |

**Innovation:** Our "Cross-Lingual Medical Alignment" (CLMA) technique allows the model to leverage English medical knowledge while reasoning in Dagbani syntax, preventing the "hallucination" common in generic LLMs.

---

## 5. Implementation Plan (Phased Timeline)

**Phase I (6 Months): Technical Feasibility & Protocol Validation**

*   **Month 1: Data Acquisition & Ethics.** Secure IRB approval from Ghana Health Service. Recruit 20 bilingual clinicians for data labeling.
*   **Month 2-3: Dataset Curation.** Build "Sankofa-Clinical-15K," a dataset of 15,000 symptom descriptions in 3 languages mapped to clinical codes.
*   **Month 4: Model Training.** Fine-tuning LLMs on GPU clusters (NVIDIA A100s). Implement "Human-in-the-loop" validation.
*   **Month 5: Benchmarking.** Conduct "Turing Triage Tests" comparing AI output vs. Panel of 3 Physicians. **KPI: >85% Sensitivity.**
*   **Month 6: Pilot Prep.** Deployment of the SMS/WhatsApp gateway for a 500-user closed beta in Tamale, Ghana.

---

## 6. Team & Capabilities

*   **Fuseini Mohammed (PI):** Expert AI Developer with a track record in localized NLP. Expertise in SVG/Web-based systems and LLM deployment in resource-constrained environments.
*   **Clinical Lead (TBD):** Seeking a MD/MPH from University for Development Studies (UDS), Tamale, specializing in Tropical Medicine.
*   **Strategic Partners:**
    *   *Ghana Health Service (GHS):* Primary data partner and prospective end-user.
    *   *Technical Advisor:* TBD (US-based Academic AI Researcher for NIH compliance).

---

## 7. Budget Justification ($304,850)

| Category | Cost | Justification |
| :--- | :--- | :--- |
| **Personnel (PI + 2 Devs)** | $140,000 | Development of the proprietary NLP pipeline. |
| **Clinical Consultants** | $50,000 | 20 Ghanaian clinicians for data labeling and validation. |
| **Computing (AWS/Azure)** | $45,000 | GPU compute for model fine-tuning and hosting. |
| **Pilot Operations** | $35,000 | SMS gateway fees, user stipends, local field coordinators. |
| **Indirect Costs (F&A)** | $34,850 | Overhead for US-based administrative entity. |

---

## 8. Impact Metrics & Sustainability

**KPIs for Success:**
1.  **Accuracy:** 90% agreement with physician triage for "Red Flag" cases.
2.  **Usability:** 70% of users report "High Trust" in their native language interface.
3.  **Efficiency:** 30% projected reduction in unnecessary clinic visits during the pilot phase.

**Sustainability Beyond Phase I:**
*   **Phase II Application:** Seek $1.5M NIH funding for a large-scale clinical trial.
*   **B2G Revenue:** Contract with the Ghana Ministry of Health as a National Triage Gateway.
*   **B2B Revenue:** License the Multilingual NLP API to global NGOs (USAID, WHO, MSF).

---

## 9. Responsible AI Framework

SankofaHealth adheres to the **NIH AI Ethics Guidelines**:

*   **Bias Mitigation:** Data collection involves balanced gender and age demographics from Northern and Southern Ghana to avoid dialectal bias.
*   **Privacy:** All data is de-identified before model training. SMS data is encrypted at rest using AES-256 standards.
*   **Transparency:** Every AI recommendation includes a "Clinical Justification" note for the attending healthcare provider.
*   **Safety Buffer:** The system is programmed with a "conservative bias"—when in doubt, the system defaults to a higher care level (Referral) rather than home care.

---
**Submission Readiness Note:** *This proposal requires a US-based Small Business Concern (SBC) registration via SAM.gov and the SBA. Applicant Fuseini Mohammed will finalize the US-Ghana partnership structure prior to the September 5 deadline.*