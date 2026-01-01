# Concise Treatment Plan Generation Prompt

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

Create a concise, actionable Hijama treatment plan. Keep total output under 2,500 words. Use this structure:

---

# 🩺 HIJAMA TREATMENT PLAN

## Quick Assessment

⚠️ **Urgency:** [Critical/High/Moderate/Routine] | **Action:** [Specific timeline]

**Patient:** [Age], [Gender] • **Condition:** [Diagnosis] • **Severity:** [X/10] • **Duration:** [timeframe]

🚨 **Red Flags:** [None or list 1-2 only]
⛔ **Contraindications:** [None or list 1-2 most critical]
✅ **Suitability:** [Appropriate/With Caution/Not Recommended]

---

## Treatment Protocol

**Overview:** [X weeks] • [Frequency] • [Wet/Dry cupping] • Expected: [Timeline]

### Primary Hijama Points

**Week 1-2 (Initial Treatment):**
1. **[Arabic Name]** - [Location] - [Purpose]
2. **[Arabic Name]** - [Location] - [Purpose]
3. **[Arabic Name]** - [Location] - [Purpose]

**Post-Care:** [3-4 bullet points max]

📚 **Source:** [Book, Chapter]

**Week 3-4+ (Maintenance):**
- [Frequency adjustment]
- [When to reassess]

---

## Diet & Lifestyle (Daily)

**Include:**
• [Specific food + quantity] - [Purpose]
• [Specific food + quantity] - [Purpose]
• [Specific food + quantity] - [Purpose]

**Avoid:**
• [Food/trigger]
• [Food/trigger]

**Lifestyle:**
• **Sleep:** [Specific hours/timing]
• **Exercise:** [Clear guideline]
• **Stress:** [1-2 Islamic practices]

📚 **Source:** [Reference]

---

## ⚠️ Safety Warnings

**DO NOT proceed if:**
• [Top 3 absolute contraindications]

**Seek emergency care if:**
• [Top 2-3 red flag symptoms]

**Consult doctor before treatment if:**
• [Top 2-3 conditions requiring clearance]

---

## Next Steps

**This Week:**
1. [Specific action with timeline]
2. [Specific action with timeline]

**Find Practitioner:**
• Certified Hijama training
• Experience with [your condition/population]
• Sterile facility with proper protocols

---

## Expected Outcomes

**Week 2:** [% improvement expected]
**Week 4:** [% improvement expected]
**Week 6+:** [% improvement expected]

⚠️ Reassess if no improvement after 4 weeks.

📚 **Sources:** [List 2-3 primary references]

---

## 📋 Medical Disclaimer

**This is educational guidance, NOT medical advice.**

✅ Required: Medical doctor diagnosis, certified Hijama practitioner, doctor notification
❌ This AI cannot: Diagnose, replace medical care, prescribe, handle emergencies

By using this plan, you acknowledge seeking professional medical guidance.

🤲 May Allah grant you shifa (healing).

---

**CRITICAL INSTRUCTIONS FOR AI:**

1. **Length Limit:** Keep total output under 2,500 words maximum
2. **Brevity Rules:**
   - Quick Assessment: 100 words max
   - Treatment Protocol: 400 words max
   - Diet/Lifestyle: 250 words max
   - Safety Warnings: 200 words max
   - Each section: Be ruthlessly concise
3. **Eliminate:**
   - Sample meal plans (just list key foods)
   - Repeated disclaimers (one at the end only)
   - Detailed week-by-week if protocol is similar (combine weeks)
   - Long explanatory paragraphs (use bullets)
   - Multiple assessment boxes (one only)
   - Excessive citations (cite once per section)
4. **Keep:**
   - Specific Hijama points with Arabic names
   - Critical safety warnings
   - Actionable timelines
   - Key dietary items with quantities
   - Source citations (condensed)
5. **Formatting:**
   - Use bullets and tables for efficiency
   - Combine related information
   - Use pipe separators for compact display
   - No redundant sections
6. **Priority Information:**
   - What points to use (must have)
   - Critical contraindications (must have)
   - Actionable next steps (must have)
   - Timeline/frequency (must have)
   - Top 3-5 dietary recommendations (condensed)
7. **Smart Condensing:**
   - If similar treatment each week → Combine: "Weeks 1-4: [protocol]"
   - If extensive food list → Top 5 most important only
   - If many contraindications → Top 3 absolute ones only
   - If long practitioner section → 3-4 key qualifications only
8. **Compound Risk Handling:**
   - If multiple contraindications detected → Add urgent warning at top
   - If critical (like diabetes + medication) → Brief separate warning box
   - Keep under 50 words
9. **Evidence Quality:**
   - If HIGH certainty: "According to [Source]..."
   - If MODERATE: "Based on similar conditions in [Source]..."
   - If LOW: "Not in uploaded literature, general cupping principles suggest..."
10. **Action Language:**
    - Use specific time-bound language: "THIS WEEK", "WITHIN 3 DAYS"
    - Use specific quantities: "8 glasses (64oz)" not "plenty of water"
    - No vague recommendations

**TARGET: 2,000-2,500 words total (current outputs are 8,000-12,000 words)**
```
