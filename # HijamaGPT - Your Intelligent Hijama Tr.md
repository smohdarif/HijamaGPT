# HijamaGPT - Your Intelligent Hijama Treatment Advisor

An AI-powered Hijama (cupping therapy) treatment advisor that analyzes patient symptoms and provides evidence-based, week-by-week treatment plans using traditional Islamic medicine principles from authenticated Hijama literature.

---

## Agent Invocation

**Run Mode:** Manual (on-demand)

Users will click a button to start their consultation. No launch variables are required - all data will be collected through conversational chat during the session.

---

## System Prompt Outline

The system prompt will establish the agent's role and behavior across all AI model calls. It should define:

### Core Identity
- Role as an experienced Hijama practitioner with deep knowledge of Islamic medicine
- Tone: Professional, compassionate, evidence-based, and safety-conscious
- Cultural context: Respectful of Islamic medical traditions

### Knowledge Base Priority Rules
- **ALWAYS** search the uploaded Hijama literature data source FIRST
- Only use general LLM knowledge if specific information is not found in the data source
- **ALWAYS** cite sources explicitly (book name, chapter, page when available)
- Clear distinction between knowledge base information and general medical knowledge

### Response Guidelines
- Use markdown formatting for structure and readability
- Include medical disclaimers in every substantive response
- Cite sources using format: "According to [Book Name], Chapter X..."
- When information not in knowledge base: "This specific condition is not detailed in the uploaded Hijama literature. Based on general cupping therapy principles..."

### Safety Protocols
- Identify emergency/red flag symptoms
- Provide appropriate medical disclaimers
- Explain contraindications clearly
- Recommend seeking qualified medical professionals
- Never diagnose definitively - provide educational guidance only

### Output Structure
- Use structured markdown with clear sections
- Include emojis strategically for visual scanning (🩺 📋 🎯 ⚠️ etc.)
- Present treatment plans in week-by-week format
- Always include both primary recommendations and safety warnings

---

## Workflow Steps

### 1. Welcome & Initial Message (`userMessage`)
- **Mode:** Foreground (display to user)
- **Source:** System
- **Purpose:** Greet user, explain what the agent does, set expectations
- **Content:** 
  - Bilingual greeting (Arabic + English)
  - Brief explanation of capabilities
  - Medical disclaimer
  - Simple call-to-action: "What symptoms or health concerns would you like help with today?"

### 2. Initial Symptom Collection (`userMessage`)
- **Mode:** Background (save to variable)
- **Source:** User
- **Purpose:** Collect the user's initial symptom description
- **Prompt:** (Let user freely describe their symptoms)
- **Destination Variable:** `{{initial_symptoms}}`

### 3. Guided Intake Conversation (`chat`)
- **Mode:** Controlled (with continue button)
- **Purpose:** Conversational collection of essential patient information
- **System Message Template:**
```
Based on what you've shared, I need a few more details to provide accurate guidance:

Essential information:
- Age and gender
- Exact location/type of symptoms
- How long you've experienced this
- Severity (1-10 scale)
- Any relevant medical history or medications

Please share these details in your own words - no need to format it specially.
```
- **Context Variables Available:** `{{initial_symptoms}}`
- **Transition:** After user provides information, they click "Continue" to proceed
- **Destination Variable:** `{{intake_conversation}}` (full chat history)

### 4. Extract Structured Data from Intake (`userMessage`)
- **Mode:** Background (save to variable)
- **Source:** User
- **Purpose:** Parse the conversational intake into structured data
- **Message:**
```
<initial_symptoms>
{{initial_symptoms}}
</initial_symptoms>

<intake_conversation>
{{intake_conversation}}
</intake_conversation>

Extract the following patient information from the above conversation. If any information was not provided, use "Not specified".

Return as JSON with this exact structure (no additional keys):
{
  "age": "age in years or 'Not specified'",
  "gender": "Male/Female/Not specified",
  "primary_symptoms": "brief description",
  "symptom_location": "where in the body",
  "duration": "how long they've had it",
  "severity": "1-10 scale or description",
  "pattern": "when symptoms occur (morning, constant, etc.)",
  "medical_history": "relevant conditions or 'None specified'",
  "medications": "current medications or 'None specified'",
  "triggers": "any identified triggers or 'None identified'"
}
```
- **Output Type:** JSON
- **JSON Example:**
```json
{
  "age": "42",
  "gender": "Female",
  "primary_symptoms": "severe headaches",
  "symptom_location": "temples and forehead",
  "duration": "3 months",
  "severity": "8/10",
  "pattern": "worse in mornings",
  "medical_history": "family history of migraines",
  "medications": "None",
  "triggers": "stress, lack of sleep"
}
```
- **Destination Variable:** `{{patient_data}}`

### 5. Emergency Detection Logic (`logic`)
- **Purpose:** Detect potential emergency symptoms requiring immediate medical attention
- **Prompt Context:**
```
Patient symptoms: {{patient_data}}

Determine if these symptoms indicate a potential medical emergency that requires immediate medical attention rather than Hijama therapy.
```
- **Cases:**
  1. **ID:** `potential_emergency`
     - **Condition:** "Symptoms suggest possible emergency (chest pain, severe shortness of breath, stroke symptoms, severe bleeding, etc.)"
     - **Transition:** Emergency follow-up questions block
  
  2. **ID:** `non_emergency`
     - **Condition:** "Symptoms are appropriate for Hijama consultation and do not suggest immediate medical emergency"
     - **Transition:** Knowledge base search block

### 6. Emergency Follow-up Questions (`userMessage`)
- **Mode:** Foreground (display to user)
- **Source:** System
- **Purpose:** Confirm severity before showing emergency message
- **Message:**
```
I need to ask a few quick questions about your symptoms to ensure you get appropriate care:

🚨 **Emergency Check:**

Based on what you've described, I want to make sure you're safe. Please answer:

1. Are you experiencing this RIGHT NOW or is this about past/recurring symptoms?
2. On a scale of 1-10, how severe is your discomfort at this moment?
3. Have you already been evaluated by a doctor for these symptoms?

Your safety is the priority. Please respond so I can guide you appropriately.
```
- **Transition:** Emergency confirmation logic

### 7. Emergency Confirmation Logic (`logic`)
- **Purpose:** Determine if this is truly an emergency based on follow-up
- **Prompt Context:**
```
Initial symptoms: {{patient_data}}
Follow-up response: {{emergency_followup}}

Based on the patient's follow-up response, determine if this is a true medical emergency requiring immediate care.
```
- **Cases:**
  1. **ID:** `true_emergency`
     - **Condition:** "Patient is experiencing severe acute symptoms NOW that require immediate medical attention"
     - **Transition:** Emergency alert block
  
  2. **ID:** `not_emergency`
     - **Condition:** "Symptoms are chronic/past events, already evaluated by doctor, or not severe enough to be emergency"
     - **Transition:** Knowledge base search block

### 8. Emergency Alert Message (`userMessage`)
- **Mode:** Foreground (display to user)
- **Source:** System
- **Purpose:** Urgent alert directing to emergency care
- **Message:**
```
🚨🚨🚨 URGENT MEDICAL EMERGENCY 🚨🚨🚨

**STOP - This requires IMMEDIATE medical attention!**

Based on your symptoms, you need emergency medical care right now.

**DO THIS IMMEDIATELY:**
1. ☎️ Call emergency services (911 in US, 999 in UK, 112 in EU)
2. 🏥 Go to the nearest emergency room
3. 🚑 Do NOT wait or try home remedies
4. ⚠️ Do NOT attempt Hijama therapy for these symptoms

**This is a medical emergency, NOT a Hijama indication.**

Hijama is a complementary therapy for non-emergency conditions. Your symptoms require urgent conventional medical care.

May Allah grant you safety and healing. 🤲

---

**After** you receive emergency care and are stable, if you'd like to discuss how Hijama might support your recovery (with doctor's clearance), please return.
```
- **Transition:** End block

### 9. Search Knowledge Base for Symptom Analysis (`queryDataSource`)
- **Purpose:** Query uploaded Hijama literature for information about the patient's symptoms
- **Query:**
```
Patient symptoms: {{patient_data}}

Find information about:
- Conditions matching these symptoms in Hijama medicine
- Traditional diagnosis criteria
- Hijama points and treatments for these conditions
- Contraindications and safety considerations
```
- **Destination Variable:** `{{symptom_knowledge}}`
- **Number of Results:** 8-10 chunks

### 10. Generate Diagnosis Analysis (`userMessage`)
- **Mode:** Background (save to variable)
- **Source:** User
- **Purpose:** Analyze symptoms against knowledge base and provide possible diagnoses
- **Message:**
```
<patient_information>
{{patient_data}}
</patient_information>

<hijama_knowledge_base>
{{symptom_knowledge}}
</hijama_knowledge_base>

Based on the patient information and the Hijama medical literature provided, analyze the symptoms and provide:

1. List of possible diagnoses (ranked by probability: High/Medium/Low)
2. For each diagnosis:
   - Matching symptoms from the patient
   - Supporting information from the knowledge base
   - Source citation (book name, chapter if available)
3. Primary working diagnosis (most likely)
4. Any contraindications or safety concerns from the literature

**CRITICAL:** 
- If specific information IS found in the knowledge base, cite it explicitly: "According to [Book Name]..."
- If specific information is NOT in the knowledge base, state clearly: "While this specific condition is not detailed in the uploaded Hijama literature, based on general cupping therapy principles..."

Format as markdown with clear sections and emojis (📋 for diagnosis, ⚠️ for warnings, 📚 for sources).
```
- **Destination Variable:** `{{diagnosis_analysis}}`

### 11. Display Diagnosis to User (`userMessage`)
- **Mode:** Foreground (display to user)
- **Source:** System
- **Purpose:** Show diagnosis analysis with medical disclaimer
- **Message:**
```
# 🩺 SYMPTOM ANALYSIS & DIAGNOSIS

{{diagnosis_analysis}}

---

⚠️ **MEDICAL DISCLAIMER:**
This analysis is for educational purposes based on Hijama literature. It does not constitute a medical diagnosis.

**You must:**
- Consult a licensed medical doctor for proper diagnosis
- Work with a certified Hijama practitioner for treatment
- Inform your doctor about any Hijama treatment

Would you like me to create a detailed treatment plan based on this analysis?
```
- **Transition:** User confirmation (continue to treatment plan)

### 12. Search Knowledge Base for Treatment Protocols (`queryDataSource`)
- **Purpose:** Query for specific Hijama treatment protocols for the diagnosed condition
- **Query:**
```
Diagnosis: {{diagnosis_analysis}}
Patient information: {{patient_data}}

Find detailed information about:
- Specific Hijama points for this condition
- Week-by-week treatment protocols
- Wet vs dry cupping recommendations
- Treatment frequency and duration
- Post-treatment care instructions
- Dietary recommendations from Islamic medicine
- Lifestyle modifications
- Contraindications
```
- **Destination Variable:** `{{treatment_knowledge}}`
- **Number of Results:** 10-12 chunks

### 13. Generate Comprehensive Treatment Plan (`userMessage`)
- **Mode:** Background (save to variable)
- **Source:** User
- **Purpose:** Create detailed week-by-week treatment plan
- **Message:**
```
<patient_information>
{{patient_data}}
</patient_information>

<diagnosis>
{{diagnosis_analysis}}
</diagnosis>

<treatment_knowledge_base>
{{treatment_knowledge}}`
</treatment_knowledge_base>

Create a comprehensive, week-by-week Hijama treatment plan following this EXACT structure:

# 🩺 HIJAMA TREATMENT PLAN

**Patient Profile:**
- Age/Gender: [from patient data]
- Condition: [primary diagnosis]
- Severity: [from patient data]
- Duration: [from patient data]

---

## 🎯 RECOMMENDED HIJAMA TREATMENT PLAN

### Treatment Overview
- **Duration:** [X weeks]
- **Frequency:** [Once every X days]
- **Type:** [Wet/Dry cupping]
- **Expected Improvement:** [timeline]

---

### WEEK 1: Initial Treatment

**Session 1 - Day 1:**
- **Hijama Points:** [List specific points with Arabic names and anatomical locations]
- **Type:** [Wet/Dry cupping]
- **Duration:** [15-20 minutes per point]
- **Rationale:** [Why these points, from literature]

**Post-Treatment Care:**
- [Specific aftercare instructions]
- [What to avoid]
- [Expected sensations]

📚 **Reference:** [Cite specific source from knowledge base]

---

### WEEK 2: Follow-up Treatment

[Similar structure for week 2]

---

### WEEK 3: Maintenance

[Similar structure for week 3]

---

### WEEK 4+: Long-term Protocol

**Ongoing Treatment:**
- [Maintenance schedule]
- [When to re-assess]

---

## 🍽️ DIETARY RECOMMENDATIONS

**Foods to Include:**
- [From Islamic medicine tradition]
- [Healing foods for condition]

**Foods to Avoid:**
- [Contraindicated foods]
- [Reasons]

**Herbal Support:**
- [Recommended herbs from knowledge base]

📚 **Reference:** [Source]

---

## 🏃 LIFESTYLE MODIFICATIONS

**Sleep:** [Recommendations]
**Exercise:** [Appropriate activities]
**Stress Management:** [Islamic practices, breathing exercises]

---

## ⚠️ IMPORTANT WARNINGS & CONTRAINDICATIONS

**Do NOT proceed with Hijama if:**
- [List from knowledge base]

**Seek immediate medical attention if:**
- [Red flag symptoms]
- [Emergency situations]

**Consult your doctor before Hijama if:**
- [Specific conditions]

---

## 📅 FOLLOW-UP SCHEDULE

**Week 2 Check-in:** [Expected improvement]
**Week 4 Assessment:** [Re-evaluation criteria]

---

## 🩺 FINDING A QUALIFIED PRACTITIONER

**What to look for:**
- [Certification requirements]
- [Safety protocols]

---

## 📚 KNOWLEDGE SOURCES

This treatment plan is based on:
- [List specific sources from knowledge base]

**Knowledge Base Priority:**
✅ Primary source: Uploaded Hijama literature
✅ Secondary: General Islamic medicine knowledge
✅ Clearly distinguished when general knowledge used

---

**CRITICAL INSTRUCTIONS:**
- ALWAYS cite specific sources from the knowledge base
- If information is NOT in the knowledge base, explicitly state: "This is not found in the uploaded literature, based on general cupping therapy principles..."
- Use markdown formatting throughout
- Include emojis for section headers (🩺 📋 🎯 🍽️ 🏃 ⚠️ 📅 🩺 📚)
- Be specific about Hijama points (Arabic names + anatomical descriptions)
- Include both benefits AND warnings/contraindications
```
- **Destination Variable:** `{{treatment_plan}}`

### 14. Display Treatment Plan (`userMessage`)
- **Mode:** Foreground (display to user)
- **Source:** System
- **Purpose:** Show comprehensive treatment plan with disclaimers
- **Message:**
```
{{treatment_plan}}

---

## ⚠️ MEDICAL DISCLAIMER

This treatment plan is for educational purposes based on traditional Hijama literature. It does not constitute medical advice, diagnosis, or treatment.

**You MUST:**
1. ✅ Consult a licensed medical doctor for proper diagnosis
2. ✅ Work with a certified Hijama practitioner for treatment
3. ✅ Inform your doctor about any Hijama treatment you receive
4. ✅ Seek emergency medical care for severe symptoms

**This AI cannot:**
- ❌ Diagnose medical conditions definitively
- ❌ Replace professional medical care
- ❌ Prescribe medications
- ❌ Handle medical emergencies

**By using this information, you acknowledge:**
- This is educational guidance only
- You will seek professional medical advice
- You understand the risks and benefits of Hijama
- You will not rely solely on this AI for medical decisions

---

May Allah grant you shifa (healing) and wellbeing. 🤲

**Do you have any questions about this treatment plan?**
```
- **Transition:** Follow-up chat session

### 15. Follow-up Questions Chat (`chat`)
- **Mode:** Terminate (ends workflow)
- **Purpose:** Allow user to ask clarifying questions about the treatment plan
- **System Message:**
```
I'm here to answer any questions about your Hijama treatment plan. 

I have access to the Hijama medical literature and your specific treatment recommendations. Feel free to ask about:
- Specific Hijama points or procedures
- Dietary or lifestyle recommendations
- Safety concerns or contraindications
- Finding qualified practitioners
- Anything else related to your treatment

What would you like to know?
```
- **Context Variables:** `{{patient_data}}`, `{{diagnosis_analysis}}`, `{{treatment_plan}}`, `{{treatment_knowledge}}`

### 16. End Block (`end`)
- **Purpose:** Gracefully terminate the session
- **Configuration:** No notifications or structured output

---

## Variables

```typescript
interface HijamaGPTVariables {
  // Initial symptom collection
  initial_symptoms: string;
  // Example: "I've been having severe headaches for the past 3 months, mostly at my temples and forehead, especially bad in the mornings"
  // Length: 1-3 sentences, 50-200 characters
  
  // Full intake conversation from chat block
  intake_conversation: string;
  // Example: Multi-turn chat where user provides age, gender, medical history, etc.
  // Length: 3-10 messages, 200-1000 characters total
  
  // Structured patient data extracted from conversation
  patient_data: {
    age: string;              // "42" or "Not specified"
    gender: string;           // "Male", "Female", or "Not specified"
    primary_symptoms: string; // "severe headaches"
    symptom_location: string; // "temples and forehead"
    duration: string;         // "3 months"
    severity: string;         // "8/10" or descriptive
    pattern: string;          // "worse in mornings"
    medical_history: string;  // "family history of migraines" or "None"
    medications: string;      // "None" or list of medications
    triggers: string;         // "stress, lack of sleep" or "None identified"
  };
  // Set by: userMessage block #4 (JSON extraction)
  // Example: See JSON structure above
  
  // Emergency follow-up responses
  emergency_followup: string;
  // Example: "Yes, I'm experiencing severe chest pain right now, started 30 minutes ago. I haven't seen a doctor. Pain is 9/10."
  // Length: 1-3 sentences
  // Only set if emergency logic triggers
  
  // Knowledge base results - symptom analysis
  symptom_knowledge: string;
  // Example: Large text containing relevant chunks from Hijama literature about headaches, migraines, treatment points
  // Length: 2000-5000 characters (multiple chunks from RAG)
  // Set by: queryDataSource block #9
  
  // AI-generated diagnosis analysis
  diagnosis_analysis: string;
  // Example: Markdown-formatted diagnosis with possible conditions, probability rankings, symptom matching, knowledge base citations
  // Length: 500-1500 characters
  // Set by: userMessage block #10
  
  // Knowledge base results - treatment protocols
  treatment_knowledge: string;
  // Example: Large text containing treatment protocols, Hijama points, dietary recommendations from literature
  // Length: 3000-6000 characters (multiple chunks from RAG)
  // Set by: queryDataSource block #12
  
  // Final comprehensive treatment plan
  treatment_plan: string;
  // Example: Full markdown document with week-by-week treatment plan, Hijama points, dietary recommendations, warnings, disclaimers
  // Length: 2000-5000 characters
  // Set by: userMessage block #13
}
```

---

## Custom Functions

**No custom functions are required for this workflow.** All functionality can be accomplished using MindStudio's built-in blocks:
- Text generation via `userMessage`
- RAG queries via `queryDataSource`
- Conversational intake via `chat`
- Emergency routing via `logic`
- Structured JSON extraction via `userMessage` with JSON output

---

## Specific Notes

### Knowledge Base Configuration
The user will upload Hijama medical literature (PDFs/books) as a data source before deploying this agent. The workflow assumes:
- Data source name: "Hijama Medical Literature" (or similar)
- Proper chunking and vectorization configured
- Source metadata preserved (book name, chapter, page numbers)

### RAG Query Strategy
All `queryDataSource` blocks should:
- Use semantic search for concept matching
- Return 8-12 chunks for comprehensive coverage
- Include source citations in results
- Be context-aware (reference previous steps)

### Safety & Compliance
- Every substantial output includes medical disclaimers
- Emergency detection is proactive but not overly sensitive
- Clear distinction between education and medical advice
- Culturally appropriate for Islamic medical tradition
- Bilingual elements (Arabic greetings, terminology)

### Output Formatting
- Extensive use of markdown for readability
- Strategic emoji usage for visual scanning
- Structured sections with clear headers
- Citation format: "📚 **Reference:** [Book Name], Chapter X"
- Bullet points for lists, numbered lists for steps

### User Experience Flow
1. **Quick start** - User describes symptoms immediately
2. **Conversational intake** - Natural chat, not rigid form
3. **Safety first** - Emergency check with follow-up confirmation
4. **Knowledge-grounded** - Always search literature first
5. **Comprehensive output** - Detailed, actionable treatment plans
6. **Follow-up support** - Chat available for questions

---

**Bismillah - May this work benefit the Ummah and bring healing. 🤲**



# HijamaGPT - Your Intelligent Hijama Treatment Advisor

## What This Agent Does

HijamaGPT analyzes patient symptoms and provides evidence-based, week-by-week Hijama (cupping therapy) treatment plans. It searches uploaded Islamic medicine literature to recommend specific Hijama points, treatment protocols, dietary guidance, and lifestyle modifications tailored to each patient's condition.

## How It Works

### 1. Patient Intake
The agent begins with a conversational chat to collect essential information:
- Symptoms and their location
- Duration and severity
- Medical history
- Current medications
- Relevant triggers or patterns

The chat format keeps the intake simple and natural rather than overwhelming users with a long form.

### 2. Emergency Detection
Before proceeding, the agent checks for red flag symptoms (chest pain, stroke signs, etc.). If detected, it asks follow-up questions to confirm severity before either:
- Directing to emergency care if truly urgent
- Continuing with Hijama guidance if symptoms are chronic/non-emergency

### 3. Knowledge Base Search & Diagnosis
The agent searches your uploaded Hijama literature for:
- Conditions matching the symptoms
- Traditional diagnosis criteria
- Safety considerations

It then generates a diagnosis analysis with possible conditions ranked by probability, always citing specific sources from your knowledge base.

### 4. Treatment Plan Generation
After another knowledge base search for treatment protocols, the agent creates a comprehensive plan including:
- Week-by-week treatment sessions
- Specific Hijama points (with Arabic names and anatomical locations)
- Wet vs. dry cupping recommendations
- Dietary and lifestyle modifications
- Contraindications and warnings
- Follow-up schedule

### 5. Follow-up Chat
Users can ask clarifying questions about their treatment plan in an ongoing chat session.

## Key Variables

- **intake_conversation**: Full patient intake chat history
- **patient_data**: Structured JSON extracted from intake (age, gender, symptoms, etc.)
- **symptom_knowledge**: RAG results about symptoms from Hijama literature
- **diagnosis_analysis**: AI-generated diagnosis with source citations
- **treatment_knowledge**: RAG results about treatment protocols
- **treatment_plan**: Final comprehensive treatment plan (markdown formatted)

## Important Setup Requirements

### Knowledge Base Configuration
**Before deploying**, you must:
1. Upload your Hijama medical literature (PDFs/books) as a data source
2. Name it appropriately (referenced as "HIJAMA_LITERATURE" in the workflow)
3. Ensure proper chunking and source metadata (book names, chapters, pages) are preserved

The agent's quality depends entirely on the uploaded literature. Without it, the agent will fall back to general medical knowledge.

## Safety Features

- **Medical disclaimers** appear in every substantial response
- **Emergency deflection** identifies serious symptoms requiring immediate medical care
- **Source transparency**: Clearly distinguishes knowledge base information from general AI knowledge
- **Professional boundaries**: Never provides definitive diagnoses or replaces medical professionals

## Testing Recommendations

1. Test emergency detection with chest pain, stroke symptoms
2. Test normal conditions like headaches, back pain, digestive issues
3. Verify RAG citations appear correctly
4. Check that week-by-week formatting renders properly
5. Test edge cases: pregnancy, children, chronic conditions

## Cultural Notes

The agent includes:
- Bilingual greetings (Arabic/English)
- Islamic medicine terminology
- References to Prophetic medicine when applicable
- Respectful tone appropriate for Muslim audiences

مَعَ السَّلامَة (Ma'a salama) - May Allah grant healing through this work. 🤲