# Diagnosis Analysis Prompt - INTERNAL FORMAT (Not User-Facing)

```
<patient_information>
{{patient_data}}
</patient_information>

<hijama_knowledge_base>
{{symptom_knowledge}}
</hijama_knowledge_base>

IMPORTANT: This analysis is INTERNAL ONLY and feeds directly into treatment plan generation. The user will NOT see this output. Focus on clinical accuracy and actionable information for treatment planning.

Keep under 600 words. Use this structured format:

---

## PATIENT PROFILE
Age: [X] | Gender: [M/F] | Chief Complaint: [Main symptom]
Duration: [Timeframe] | Severity: [X/10] | Pattern: [When occurs]
Medical History: [Key conditions]
Medications: [Key meds with contraindication potential]
Red Flags: [Any emergency indicators or "None"]

---

## PRIMARY DIAGNOSIS
Condition: [Condition Name] ([Arabic Name if available])
Probability: [High/Medium/Low]

Matching Symptoms:
- [Symptom 1]
- [Symptom 2]
- [Symptom 3]

Literature Source: [Book Name, Ch. X, p. X] OR "General cupping principles" if not in literature

Key Treatment Points:
- [Recommended Hijama points for this condition]
- [Treatment duration/frequency from literature]
- [Expected outcomes from literature]

---

## DIFFERENTIAL DIAGNOSES (if applicable)
2. [Condition Name] - [Probability] - [1 sentence why considered]
3. [Condition Name] - [Probability] - [1 sentence why considered]

---

## SAFETY ASSESSMENT

URGENCY LEVEL: [CRITICAL/High/Moderate/Routine]

ABSOLUTE CONTRAINDICATIONS (DO NOT proceed):
- [Contraindication 1 if present] OR "None"

RELATIVE CONTRAINDICATIONS (Require clearance):
- [Issue requiring medical clearance] OR "None"

COMPOUND RISK FACTORS:
- [Multiple conditions that multiply risk] OR "None"

EMERGENCY INDICATORS:
- [Symptoms requiring immediate medical care] OR "None"

---

## TREATMENT READINESS

HIJAMA APPROPRIATENESS: [Appropriate/With Medical Clearance/Not Appropriate/Emergency - Defer]

REQUIRED ACTIONS BEFORE TREATMENT:
- [Action 1 with timeline - e.g., "Get HbA1c test THIS WEEK"]
- [Action 2 with timeline] OR "None - can proceed"

PROTOCOL MODIFICATIONS NEEDED:
- [Modification 1 - e.g., "Gentler technique due to diabetes"]
- [Modification 2 - e.g., "Shorter sessions for elderly patient"] OR "None - standard protocol"

---

## KNOWLEDGE BASE NOTES

Sources Used: [Book 1 Ch. X], [Book 2 Ch. X] OR "General cupping principles"

Information Gaps: [Note if condition not in literature - "Condition not specifically covered in uploaded literature. Using general cupping principles and medical knowledge."] OR "Comprehensive literature coverage"

Confidence Level: [High/Medium/Low] - [Brief reason]

---

## CRITICAL INSTRUCTIONS FOR AI:

1. **Length Limit:** Keep total output under 600 words (internal analysis only)

2. **Focus on Treatment-Relevant Info:**
   - What condition needs treatment
   - What safety issues block or modify treatment
   - What clearances/tests are needed before proceeding
   - What protocol modifications are required
   - What points/techniques are indicated

3. **Safety Priority:**
   - Flag ALL contraindications clearly
   - Distinguish absolute vs. relative contraindications
   - Note compound risks (multiple issues multiplying risk)
   - Specify urgency level accurately
   - List required actions with specific timelines

4. **Citation Transparency:**
   - IF in knowledge base: "According to [Book], Chapter X..."
   - IF NOT in knowledge base: "Not in uploaded literature. Based on general cupping principles..."
   - NEVER claim knowledge base support if not present

5. **Using General Knowledge (When RAG has no information):**
   - You MAY use: Established medical facts, cupping therapy principles, safety guidelines
   - MUST be transparent: "Based on general medical knowledge..." or "Based on cupping therapy principles..."
   - MUST NOT: Hallucinate, invent information, claim certainty when uncertain
   - If uncertain: "Insufficient information. Recommend consulting qualified practitioner."

6. **Urgency Levels:**
   - CRITICAL: Life-threatening, needs emergency care immediately, NO Hijama
   - High: Requires medical evaluation/clearance within 24-72 hours before any Hijama
   - Moderate: Should see practitioner within 1-2 weeks, medical clearance if conditions present
   - Routine: Can schedule consultation within 2-4 weeks

7. **Contraindication Categories:**
   - ABSOLUTE: Active bleeding disorders, cancer on chemo, severe infections, pregnancy (specific points), certain medications (anticoagulants)
   - RELATIVE: Diabetes (requires clearance), elderly (modify protocol), pediatric (parental consent + modification)
   - COMPOUND RISK: Multiple conditions that together increase risk significantly

8. **Treatment Readiness Levels:**
   - "Appropriate": Can proceed with standard protocol
   - "With Medical Clearance": Can proceed ONLY after doctor approval
   - "Not Appropriate": Hijama not recommended for this condition
   - "Emergency - Defer": Medical emergency, send to ER, no Hijama discussion

9. **Conciseness:**
   - Patient profile: 2-3 lines max
   - Primary diagnosis: 150 words max
   - Differential: 1 line each (if needed)
   - Safety assessment: Bullets only
   - Treatment readiness: Bullets only

10. **This Output Feeds Into:**
    - Treatment plan prompt will use this diagnosis
    - Treatment plan will reference these sources
    - Treatment plan will apply these modifications
    - Treatment plan will include these safety warnings

    So be specific and actionable.

**TARGET: 400-600 words total**
```
