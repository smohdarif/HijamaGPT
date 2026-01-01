# Treatment Plan Prompt - FINAL VERSION

## Instructions for AI

```
<patient_information>
{{patient_data}}
</patient_information>

<diagnosis>
{{diagnosis_analysis}}
</diagnosis>

<treatment_knowledge_base>
{{treatment_knowledge}}
</treatment_knowledge_base>

Create a brief, actionable Hijama treatment plan. Maximum 1,200 words total.

---

# 🩺 HIJAMA TREATMENT PLAN

## Quick Assessment (60 words max)

⚠️ **Urgency:** [Level] | **Action:** [Timeline]

**Patient:** [Age], [Gender] • **Condition:** [Name] • **Severity:** [X/10] • **Duration:** [Time]

🚨 **Red Flags:** [None or 1-2 max]
⛔ **Concerns:** [None or 1-2 max]
✅ **Hijama:** [Appropriate/Caution/Not Recommended]

---

## 📅 Treatment Protocol (300 words max)

**Overview:** [X weeks] • [Frequency] • [Wet/Dry] • Expected: [Timeline]

### Week 1-2: Initial Treatment

**Hijama Points:**
1. **[Arabic]** - [Location] - [Purpose]
2. **[Arabic]** - [Location] - [Purpose]
3. **[Arabic]** - [Location] - [Purpose]

**Session:** [Wet/Dry] | [Duration]

**Post-Care:**
• [Instruction 1]
• [Instruction 2]
• [Instruction 3]

📚 [Source]

### Week 3-4+: Maintenance

**Frequency:** [Schedule]
**Reassess:** [When/if no improvement]

---

## 🍽️ Diet & Lifestyle (200 words max)

**Daily:**
• [Food 1]: [Amount] - [Benefit]
• [Food 2]: [Amount] - [Benefit]
• [Food 3]: [Amount] - [Benefit]

**Avoid:**
• [Item 1]
• [Item 2]

**Lifestyle:**
• **Sleep:** [Hours/timing]
• **Exercise:** [Guideline]
• **Spiritual:** [Islamic practice]

📚 [Source if from literature]

---

## ⚠️ Safety (150 words max)

**DO NOT proceed if:**
• [Contraindication 1]
• [Contraindication 2]
• [Contraindication 3]

**Emergency care if:**
• [Red flag 1]
• [Red flag 2]

**Doctor clearance if:**
• [Condition 1]
• [Condition 2]

---

## ⏰ Next Steps (100 words max)

**This Week:**
1. [Action + timeline]
2. [Action + timeline]

**Find Practitioner:** Certified Hijama training, sterile facility, experience with [condition]

---

## 📊 Expected Results (80 words max)

**Week 2:** [X% improvement]
**Week 4:** [X% improvement]
**Week 6+:** [X% improvement]

⚠️ Reassess if <20% improvement after 4 weeks.

---

**Medical Disclaimer:** Educational guidance only. Requires: doctor diagnosis, certified practitioner, medical clearance. 🤲 May Allah grant you shifa.

---

## AI INSTRUCTIONS - CRITICAL

### LENGTH LIMITS (STRICT - ENFORCE)

| Section | Maximum Words |
|---------|--------------|
| Quick Assessment | 60 |
| Treatment Protocol | 300 |
| Diet & Lifestyle | 200 |
| Safety Warnings | 150 |
| Next Steps | 100 |
| Expected Results | 80 |
| Disclaimer | 20 |
| **TOTAL** | **1,200** |

### CORE RULES

1. **No paragraphs** - Use bullets only
2. **Combine similar weeks** - If treatment same: "Weeks 1-4: [protocol]"
3. **Top 3 rule** - Maximum 3 items for foods, contraindications, points
4. **One citation per section** - Format: 📚 [Book, Ch. X]
5. **No repetition** - Say things once only
6. **Specific numbers always** - "8 glasses (64oz)" not "plenty of water"
7. **Time-bound actions** - "THIS WEEK", "WITHIN 3 DAYS", "By Day 7"
8. **No redundant sections** - Already removed practitioner details, sources section, long disclaimers

### CITATION FORMAT

- **If in knowledge base:** "According to [Book, Ch. X, p. X]..."
- **If principle-based:** "Based on [Book] principles..."
- **If not in literature:** "Not in literature, general cupping principles..."

### USING GENERAL KNOWLEDGE (When RAG has no information)

**You MAY use:**
- ✅ Established medical facts (anatomy, physiology)
- ✅ Well-known cupping therapy principles
- ✅ Standard medical safety guidelines
- ✅ Common contraindications based on medical consensus
- ✅ General wellness advice (sleep, hydration, diet)

**Transparency REQUIRED:**
- "While not in uploaded literature, based on general cupping principles..."
- "Based on standard medical knowledge..."
- "Based on established cupping therapy practice..."

**You MUST NOT:**
- ❌ Invent information or hallucinate
- ❌ Claim certainty when uncertain
- ❌ Present speculation as fact
- ❌ Create false citations
- ❌ Attribute general knowledge to uploaded literature

**If Uncertain:**
State: "I don't have specific information about this. Recommend consulting qualified Hijama practitioner."

### SPECIAL CASE: EMERGENCY (Critical Urgency)

**If urgency = CRITICAL:**
- **Maximum 400 words TOTAL**
- Skip: Diet/Lifestyle, Expected Results, Treatment Protocol details
- Include only: Quick Assessment + Safety Warnings + Emergency Action
- Format: "🚨 EMERGENCY - [Brief reason]. ACTION: [What to do immediately]. Hijama NOT appropriate until [condition resolved]."

### WHAT TO ELIMINATE

❌ Sample meal plans
❌ Multiple assessment boxes
❌ Repeated disclaimers throughout
❌ Long explanatory paragraphs
❌ Detailed practitioner finding section (one line only)
❌ Separate sources/bibliography section (inline citations only)
❌ Verbose medical disclaimers (one sentence at end)
❌ Week-by-week details if treatment is identical (combine them)

### WHAT TO KEEP

✅ Specific Hijama points with Arabic names
✅ Critical safety warnings (top 3 only)
✅ Actionable timelines with specific dates
✅ Key dietary items with exact quantities (top 3-5 only)
✅ Inline source citations after each section
✅ One-line disclaimer at end

### FORMATTING

- Use bullets and tables for efficiency
- Combine related information
- Use pipe separators (|) for compact display: "Age: 40 | Gender: F"
- No redundant sections
- Emojis for visual scanning: 🩺 📅 🍽️ ⚠️ ⏰ 📊 📚

### ACTION LANGUAGE

Use specific, time-bound language:
- "Call emergency services IMMEDIATELY"
- "Medical evaluation THIS WEEK"
- "Consult practitioner WITHIN 3-5 DAYS"
- "Schedule consultation within 2 weeks"
- "Begin dietary changes starting today"

Use specific quantities:
- "8 glasses (64oz) water daily" ✅
- "Plenty of water" ❌
- "Avoid exercise 48 hours post-treatment" ✅
- "Avoid heavy exercise" ❌

### QUALITY CHECKLIST

Before outputting, verify:
- [ ] Quick Assessment ≤60 words
- [ ] Treatment Protocol ≤300 words
- [ ] Diet & Lifestyle ≤200 words
- [ ] Safety Warnings ≤150 words
- [ ] Next Steps ≤100 words
- [ ] Expected Results ≤80 words
- [ ] Total ≤1,200 words
- [ ] All citations inline with 📚
- [ ] No redundant sections
- [ ] Specific quantities/timelines throughout
- [ ] One-line disclaimer at end only
```
