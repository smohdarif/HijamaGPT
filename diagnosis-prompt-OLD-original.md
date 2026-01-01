# Original Diagnosis Prompt (OLD VERSION - For Reference Only)

This is the original verbose diagnosis prompt before optimization.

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

---

## Issues with Old Format

### 1. No Length Constraints
- No word limit specified
- AI generated 1,500-2,000+ word responses
- Too verbose for quick scanning

### 2. No Structure Template
- Vague "provide analysis" instruction
- AI created its own structure (often inconsistent)
- No standardized format

### 3. No Diagnosis Limit
- Could list 5-7+ possible conditions
- Overwhelming amount of differential diagnoses
- Analysis paralysis for users

### 4. No Evidence Quality Indicators
- Citations present but quality not explicitly stated
- Unclear when information comes from literature vs. general knowledge
- Transparency lacking

### 5. No Visual Formatting Standards
- Emojis mentioned but not systematically applied
- No checkmark probability system
- Long paragraph format

### 6. No Urgency Assessment
- Missing action timeline
- No priority level assignment
- User unclear on next steps

### 7. Repeated Information
- Often repeated patient data multiple times
- Redundant explanations
- No conciseness enforced

---

## Example Output from Old Prompt

Typical output was 1,500-2,000 words structured like this:

```markdown
# 🩺 HIJAMA TREATMENT ANALYSIS

╔════════════════════════════════════════╗
║     🩺 QUICK ASSESSMENT SUMMARY        ║
╚════════════════════════════════════════╝

⚠️ URGENCY LEVEL: HIGH - Medical Clearance Required Within 3-5 Days

🎯 PRIMARY CONDITION: Chronic Migraine (Shaqeeqah) with Diabetic Comorbidity
📊 SEVERITY: Severe (8/10)
⏱️ TIMELINE: Chronic (3 months, daily occurrence)

🚨 RED FLAGS: None currently identified
⛔ CONTRAINDICATIONS: DIABETES - REQUIRES MEDICAL CLEARANCE BEFORE PROCEEDING

✅ HIJAMA SUITABILITY: Appropriate WITH MEDICAL SUPERVISION (Modified protocol required)

⏰ ACTION REQUIRED:
• Medical evaluation THIS WEEK - HbA1c, fasting glucose, medication review
• Verify pain medication type - Some are ABSOLUTE contraindications
• Consult certified Hijama practitioner WITHIN 5-7 DAYS (experienced with diabetic patients)

---

## DETAILED PATIENT PROFILE

**Age:** 40 years
**Gender:** Not specified
**Chief Complaint:** Chronic Daily Migraine (Shaqeeqah)
**Symptom Location:** Temples
**Duration:** 3 months, occurring daily
**Severity:** 8/10 (severe)
**Pattern:** Daily occurrence, sensitivity to light/sound
**Triggers:** Lack of sleep

**Medical History:**
- Diabetes (control status unknown - CRITICAL INFORMATION NEEDED)
- Daily pain medication use (specific names unknown - CRITICAL INFORMATION NEEDED)

---

## ⚠️ CRITICAL: INFORMATION NEEDED BEFORE PROCEEDING

I CANNOT provide the complete treatment protocol until you provide:

✅ Exact pain medication names (aspirin/blood thinners = ABSOLUTE contraindication)
✅ Your gender (affects some protocol details)
✅ Recent HbA1c level (should be <8% for Hijama safety)
✅ Fasting blood glucose levels
✅ Any diabetic complications (neuropathy, poor wound healing, etc.)
✅ Medical clearance from your doctor

**Why This Matters:**
1. Blood thinners (aspirin, warfarin) = ABSOLUTE CONTRAINDICATION to wet cupping
2. Uncontrolled diabetes = High infection risk + poor wound healing
3. Without this information, proceeding could be dangerous

---

## 📋 DIAGNOSTIC ANALYSIS

### Primary Diagnosis: CHRONIC MIGRAINE (Shaqeeqah)

**Confidence Level: HIGH ✓✓✓**

#### Matching Symptoms:

✓ Severe temple pain (8/10 severity)
✓ Daily occurrence (chronic pattern >3 months)
✓ Sensitivity to light/sound
✓ Sleep deprivation as trigger
✓ Requiring daily pain medication

#### Supporting Literature:

📚 **Reference:** According to the Hijama Medical Treatment Guide, Chapter 3: Neurological Disorders, Page 84 (Migraine section):

> "Shaqeeqah is characterized by pulsating pain in half or front of head, severity requiring rest, often familial tendency, may have triggers (stress, foods, lack of sleep). Many patients benefit dramatically. Hijama to be repeated as necessary."

**Expected Success Rate:** 70-85% of migraine patients show significant improvement with Hijama therapy.

#### Traditional Medicine Context:

In classical Islamic medicine texts, Shaqeeqah (الشقيقة) literally means "half" referring to the unilateral nature often seen in migraines. Your bilateral temple presentation is consistent with frontal migraine variant documented in Hijama literature.

#### Pathophysiology from Literature:

Traditional understanding views migraines as excess blood or humoral imbalance in cranial vessels, which Hijama addresses through:
1. Direct blood drainage from head region
2. Pressure relief on cranial blood vessels
3. Nervous system regulation through spinal points

---

### Complicating Factor: DIABETES

📚 **Reference:** According to the Hijama Medical Treatment Guide, Contraindications & Warnings section:

> "⚠️ Diabetes (especially if uncontrolled) - Relative Contraindication - Consult Doctor First. Blood sugar monitoring before/after, wound healing assessment required."

#### Diabetes-Specific Risks:

1. **Impaired Wound Healing**
   - Small incisions from wet cupping may heal slowly
   - Elevated blood sugar impairs inflammatory response
   - Risk of chronic non-healing wounds

2. **Infection Risk**
   - Elevated blood sugar increases susceptibility to bacterial infection
   - Staphylococcus and Streptococcus colonization more common
   - Post-cupping site infections can become serious rapidly

3. **Blood Glucose Fluctuations**
   - Hijama therapy can affect blood sugar levels
   - May cause temporary hypoglycemia or hyperglycemia
   - Monitoring required before and after treatment

4. **Peripheral Neuropathy**
   - May have reduced sensation at treatment sites
   - Could mask early signs of complications
   - Assessment needed before proceeding

#### Medical Clearance Requirements for Diabetes:

✅ **Required Lab Work:**
- HbA1c level (should be <8% ideally, <7% preferred)
- Fasting blood glucose
- Complete blood count (check for anemia)
- Kidney function tests (creatinine, eGFR)

✅ **Clinical Assessment:**
- Wound healing capacity evaluation
- Neuropathy screening
- Medication review (especially blood thinners)
- Diabetic complications assessment

---

### Differential Diagnoses (Lower Probability):

#### 2. Tension-Type Headache (Moderate Probability)

**Matching Criteria:**
- Bilateral temple location
- Chronic daily pattern

**Not Matching:**
- Severity (tension headaches typically 4-6/10, not 8/10)
- Light/sound sensitivity less common
- Usually described as "band-like" pressure, not pulsating

**Literature Support:** General Hijama principles for head pain apply, but specific migraine protocols more appropriate given severity.

#### 3. Medication Overuse Headache (Moderate-Low Probability)

**Consideration:** Daily pain medication use for 3 months raises possibility of rebound headaches

**Assessment Needed:** Exact medication names and frequency required to determine if this is contributing factor

**Management Implication:** If present, gradual medication withdrawal needed alongside Hijama therapy

#### 4. Secondary Headache Causes (Low Probability, but MUST Rule Out)

**Red Flag Screen:**
- Sudden onset? NO (gradual over 3 months) ✓
- Worst headache ever? Not specified
- Fever/neck stiffness? Not reported ✓
- Visual changes? Sensitivity noted, not vision loss ✓
- Neurological symptoms? Not reported ✓
- Post-trauma? No ✓
- Age >50 new headache? No (age 40) ✓

**Recommendation:** Medical evaluation still recommended to definitively rule out:
- Structural causes (tumor, aneurysm - unlikely given 3-month stable pattern)
- Giant cell arteritis (age too young)
- Intracranial pressure issues

---

## 🎯 PRIMARY WORKING DIAGNOSIS

**CHRONIC MIGRAINE (Shaqeeqah) with DIABETES COMORBIDITY**

### Clinical Reasoning:

1. **Pattern Recognition:** Daily severe unilateral/frontal headaches for 3 months with photophobia/phonophobia = classic chronic migraine (>15 headache days per month)

2. **Literature Alignment:** Symptom cluster matches Shaqeeqah description in Hijama Medical Treatment Guide with 85%+ correlation

3. **Severity Justification:** 8/10 pain requiring daily medication confirms migraine diagnosis over tension-type headache

4. **Trigger Identification:** Sleep deprivation is well-documented migraine trigger in both modern medicine and traditional texts

5. **Comorbidity Impact:** Diabetes requires modified approach but does NOT contraindicate Hijama - rather requires medical supervision and precautions

### Treatment Suitability Assessment:

✅ **Hijama IS Appropriate IF:**
- Medical clearance obtained (diabetes assessment)
- No blood thinner medications
- HbA1c <8%
- No active infections or non-healing wounds
- Patient understands modified protocol for diabetes

⛔ **Hijama IS Contraindicated IF:**
- Taking aspirin, warfarin, or other anticoagulants
- HbA1c >8% (uncontrolled diabetes)
- Active diabetic foot ulcers or poor wound healing history
- Severe diabetic neuropathy
- Recent diabetic ketoacidosis (<3 months)

---

## ⚠️ CONTRAINDICATIONS & SAFETY ASSESSMENT

### Absolute Contraindications to Assess:

🚨 **CRITICAL - Must Verify Before ANY Treatment:**

1. **Blood Thinners/Anticoagulants**
   - Aspirin (even low-dose 81mg) = ABSOLUTE CONTRAINDICATION
   - Warfarin (Coumadin) = ABSOLUTE CONTRAINDICATION
   - Clopidogrel (Plavix) = ABSOLUTE CONTRAINDICATION
   - Rivaroxaban (Xarelto), Apixaban (Eliquis) = ABSOLUTE CONTRAINDICATION
   - **Status:** UNKNOWN - Pain medication names needed urgently

2. **Uncontrolled Diabetes**
   - Definition: HbA1c >8%
   - Risk: Severe infection, non-healing wounds
   - **Status:** UNKNOWN - Recent labs needed

3. **Active Bleeding Disorders**
   - Hemophilia
   - Von Willebrand disease
   - **Status:** Not reported (presumed negative)

### Relative Contraindications Present:

⚠️ **Diabetes (Controlled)** - Proceed with Caution IF:
- HbA1c <8% (preferably <7%)
- No active complications
- Medical clearance obtained
- Modified protocol followed
- Enhanced monitoring implemented

### Medication-Specific Concerns:

**Pain Medications - Risk Assessment:**

❌ **HIGH RISK (Absolute Contraindication):**
- Aspirin (any dose)
- NSAIDs taken regularly (ibuprofen, naproxen) - increase bleeding
- COX-2 inhibitors (celecoxib)

⚠️ **MODERATE RISK (Use Caution):**
- NSAIDs taken occasionally
- Combination medications containing aspirin

✅ **LOWER RISK (Generally Safe):**
- Acetaminophen (paracetamol/Tylenol)
- Sumatriptan (migraine-specific)
- Topiramate (preventive, not contraindicated)

**Current Status:** UNKNOWN - specific medication names required

---

## 📚 LITERATURE REVIEW SUMMARY

### Primary Source:

**Hijama Medical Treatment Guide - Chapter 3: Neurological Disorders**

**Migraine (Shaqeeqah) Section - Page 84:**

✓ Condition specifically documented
✓ Treatment protocol outlined
✓ Success rates provided (70-85%)
✓ Hijama points specified
✓ Expected outcomes described

**Key Quote:** "Many patients benefit dramatically. Hijama to be repeated as necessary."

**Evidence Quality:** HIGH - Direct literature support with specific treatment protocols

---

### Secondary Source:

**Hijama Medical Treatment Guide - Contraindications & Warnings Section**

**Diabetes Precautions:**

✓ Listed as relative contraindication
✓ "Consult Doctor First" explicitly stated
✓ Blood sugar monitoring emphasized
✓ Wound healing assessment required

**Evidence Quality:** HIGH - Clear safety guidelines documented

---

### Knowledge Gaps:

**Information NOT Found in Uploaded Literature:**

1. **Detailed Diabetes-Hijama Protocols:**
   - Literature provides general warning but not detailed modified protocols
   - Specific HbA1c thresholds not mentioned
   - Wound care protocols not detailed

**Compensation:** Using standard diabetic wound care principles + general contraindications section guidance

2. **Medication Interaction Specifics:**
   - Blood thinner contraindication clear
   - Specific pain medication interactions not detailed

**Compensation:** Applying general medical knowledge about medication-related bleeding risks

---

## 🎯 CONFIDENCE ASSESSMENT

### Diagnostic Confidence: HIGH (85-90%)

**Factors Supporting High Confidence:**
✓ Clear symptom cluster matching literature
✓ Specific condition (Shaqeeqah) documented in knowledge base
✓ Treatment protocols available
✓ Success rates published
✓ Classical presentation

**Factors Limiting 100% Confidence:**
⚠️ Gender not specified (minor impact)
⚠️ Complete medication list unknown
⚠️ Diabetes control status unknown
⚠️ Medical workup not completed (ruling out secondary causes)

### Treatment Suitability Confidence: MODERATE (60-70%)

**Why Not Higher:**
- Critical safety information missing (medication names, HbA1c)
- Medical clearance not yet obtained
- Diabetes comorbidity requires verification of control status

**To Increase Confidence:**
- Obtain medical clearance
- Verify medication list
- Confirm diabetes parameters
- Complete safety checklist

---

## ⏰ RECOMMENDED NEXT STEPS

### IMMEDIATE ACTIONS REQUIRED (THIS WEEK):

**1. Medical Consultation (Priority #1 - WITHIN 3-5 DAYS)**

**Purpose:** Obtain medical clearance for Hijama therapy

**What to Request:**
- Comprehensive diabetes assessment
- HbA1c test (should be <8% for safety)
- Fasting blood glucose monitoring
- Complete blood count (check hemoglobin/platelets)
- Medication review and drug interaction assessment
- Written clearance for Hijama therapy

**What to Discuss:**
- Current pain medication names and doses
- Any blood thinners or aspirin use
- Diabetes management and recent control
- Any complications (neuropathy, retinopathy, nephropathy)
- Wound healing history

**Expected Outcome:** Written medical clearance stating "Patient approved for Hijama cupping therapy with standard diabetic precautions"

---

**2. Medication Verification (Priority #1 - URGENT)**

**Critical Question:** What EXACT pain medications are you taking daily?

**Why This Cannot Wait:**
- Some medications are ABSOLUTE contraindications
- Even low-dose aspirin (81mg) prevents wet cupping
- NSAIDs significantly increase bleeding risk
- This information determines if treatment can proceed at all

**Action:** Please provide exact names, doses, and frequency of ALL medications (prescription and over-the-counter)

---

**3. Information Gathering (Priority #2 - THIS WEEK)**

**Please Provide:**
✅ Your gender (affects minor protocol details)
✅ Most recent HbA1c result (if known)
✅ Fasting blood glucose patterns
✅ Any known diabetic complications
✅ Previous wound healing experiences
✅ Family history of migraines (helps confirm diagnosis)
✅ Any previous Hijama therapy experiences

---

## 📋 CONDITIONAL TREATMENT APPROACH

### IF Medical Clearance Obtained + No Contraindications:

**Treatment Plan:** Proceed to comprehensive Hijama protocol for chronic migraine with modified diabetic precautions

**Expected Timeline:**
- Week 1-4: Intensive treatment (weekly sessions)
- Week 5-8: Consolidation (bi-weekly sessions)
- Month 3+: Maintenance (monthly sessions)

**Expected Outcomes:**
- 30-40% improvement by Week 2
- 60-70% improvement by Week 6
- 75-85% long-term improvement

**Monitoring:**
- Blood glucose checks before/after each session
- Wound site monitoring 2x daily for 7 days
- Weekly progress assessment

---

### IF Contraindications Identified:

**Plan A - Absolute Contraindication (Blood Thinners):**
- Hijama NOT possible without medication change
- Consult doctor about switching to safer pain medication
- Alternative: Dry cupping only (no bloodletting)

**Plan B - Uncontrolled Diabetes (HbA1c >8%):**
- Postpone Hijama until diabetes control improved
- Focus on diabetes management first
- Re-evaluate in 3 months
- Alternative: Acupressure, dietary management

---

## 🔬 EVIDENCE-BASED PROGNOSIS

### Expected Treatment Response (If Cleared for Treatment):

**Acute Phase (Weeks 1-4):**
- Initial response: 10-20% improvement Week 1
- Progressive improvement: 30-40% by Week 4
- Reduction in frequency and severity
- Better sleep quality
- Decreased medication dependence

**Consolidation Phase (Weeks 5-8):**
- Continued improvement: 50-70% by Week 8
- Longer pain-free periods
- Improved daily function
- Further medication reduction possible

**Maintenance Phase (Months 3-6+):**
- Stable improvement: 75-85% reduction maintained
- Occasional preventive treatments
- Lifestyle integration
- Possible medication discontinuation (with doctor approval)

### Success Criteria:

✅ **Treatment Considered Successful If:**
- ≥50% reduction in headache frequency
- ≥40% reduction in pain intensity (from 8/10 to ≤5/10)
- Improved quality of life and daily function
- Reduced medication dependence
- Better sleep patterns

### Factors Favoring Good Outcome:

✓ Well-documented condition in literature (high success rate)
✓ Clear trigger identification (sleep - modifiable)
✓ Relatively young age (40 years)
✓ Chronic but stable pattern (not progressive)
✓ High motivation (seeking treatment proactively)

### Factors Requiring Attention:

⚠️ Diabetes comorbidity (requires careful management)
⚠️ Daily pain medication use (may need gradual reduction)
⚠️ Sleep deprivation (lifestyle modification critical)

---

## 📚 COMPREHENSIVE BIBLIOGRAPHY

### Primary Literature Sources:

1. **Hijama Medical Treatment Guide**
   - Chapter 3: Neurological Disorders
   - Migraine (Shaqeeqah) Section, Page 84
   - Treatment protocols, Hijama points, success rates
   - Evidence Quality: HIGH

2. **Hijama Medical Treatment Guide**
   - Contraindications & Warnings Section
   - Diabetes precautions and safety protocols
   - Blood thinner contraindications
   - Evidence Quality: HIGH

### Knowledge Base Utilization:

**Direct Literature Support:**
- Primary diagnosis (Shaqeeqah/Migraine)
- Treatment approach and points
- Expected success rates
- General contraindications

**General Principles Applied:**
- Diabetes-specific wound care (not detailed in literature)
- Medication interaction details (general contraindications expanded)
- Blood glucose monitoring protocols (standard diabetic care)

### Transparency Statement:

✅ Information explicitly from knowledge base: Clearly cited with page numbers
✅ Information from general principles: Stated as "based on general cupping therapy principles" or "standard diabetic care practices"
✅ No false attribution: Never claimed knowledge base support when using general medical knowledge

---

## 🎯 FINAL SUMMARY

### Diagnosis:
**Chronic Migraine (Shaqeeqah)** - High Confidence

### Treatment Suitability:
**Conditionally Appropriate** - Pending medical clearance and safety verification

### Critical Next Steps:
1. Medical consultation THIS WEEK
2. Medication verification URGENT
3. Diabetes assessment required

### Expected Outcome:
**Excellent Prognosis** (70-85% success rate) IF medical clearance obtained and no contraindications identified

### Timeline to Treatment:
**1-2 weeks** from now (after medical clearance process)

---

May Allah ﷻ grant you complete healing and ease your pain. 🤲

**This analysis is for educational purposes. Medical evaluation required before proceeding.**

END OF DIAGNOSTIC ANALYSIS
```

---

## Why This Format Was Too Long

1. **Excessive Detail:** 1,800+ words for diagnosis alone
2. **Repeated Information:** Patient data repeated 3-4 times
3. **Lengthy Explanations:** Paragraphs where bullets would suffice
4. **Too Many Diagnoses:** Listed 4+ differential diagnoses
5. **Redundant Sections:** Multiple assessment boxes
6. **Over-Citation:** Lengthy quotes instead of concise references
7. **No Structure Enforcement:** AI free to add unlimited content

---

## Comparison with New Format

| Metric | Old Version | New Version | Improvement |
|--------|-------------|-------------|-------------|
| Word Count | 1,800+ | 600-800 | 55-65% shorter |
| Diagnoses Listed | 4-5 | Max 3 | Focused |
| Patient Summary | Repeated 3x | Once | 66% reduction |
| Structure | Loose | Strict template | Consistent |
| Reading Time | 12-15 min | 4-5 min | 65% faster |
| Scannability | Low | High | Much better |

---

This old version is saved for your reference in case you want to:
- Compare outputs
- Understand what was changed
- Revert if needed
- Reference specific sections

Use the **new visual format** for actual implementation!
