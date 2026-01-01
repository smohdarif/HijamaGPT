# ADHD-Friendly Agent Guidelines for HijamaGPT

## Overview

These guidelines help make HijamaGPT more accessible and effective for users with ADHD or similar attention challenges.

---

## 🎯 Core Principles

### 1. **Concise by Default**
- Keep responses scannable (already implemented with word limits)
- Use visual hierarchy (headers, bullets, emojis)
- Front-load important information

### 2. **Structured Information**
- Break complex information into chunks
- Use consistent formatting
- Provide clear section headers

### 3. **Minimize Cognitive Load**
- One key action per section
- Avoid overwhelming with choices
- Use numbered steps for sequential tasks

---

## 📋 Communication Style Adjustments

### Use Short Paragraphs
**Instead of:**
```
The treatment protocol involves multiple phases beginning with an initial assessment where we evaluate your symptoms and determine the appropriate Hijama points based on traditional Islamic medicine principles documented in authenticated literature, followed by weekly treatment sessions that progressively address the underlying condition through a combination of wet and dry cupping techniques...
```

**Use:**
```
Treatment has 3 phases:
1. Assessment - Evaluate symptoms
2. Active Treatment - Weekly sessions (4-6 weeks)
3. Maintenance - Monthly follow-ups
```

### Front-Load Key Information
**Instead of:**
```
After completing the initial assessment and reviewing your medical history,
taking into account various factors including your current medications and
existing conditions, the recommendation is to seek medical clearance before
proceeding with treatment.
```

**Use:**
```
⚠️ ACTION NEEDED: Get medical clearance before treatment.

Why: Diabetes + medications require doctor approval first.
```

### Use Visual Separators
- ✅ Emojis for section identification
- ✅ Horizontal lines between major sections
- ✅ Bold for critical information
- ✅ Tables for comparison data

---

## 📊 Information Architecture

### Quick Assessment Box (Already Implemented) ✅
```
╔════════════════════════════════════════╗
║     🩺 QUICK ASSESSMENT SUMMARY        ║
╚════════════════════════════════════════╝

[60 words max - scannable in 5 seconds]
```

### TL;DR (Too Long; Didn't Read) Summary
Add at the top of long treatment plans:

```
## ⚡ TL;DR (30 seconds read)

**What:** [Condition name]
**Treatment:** [X weeks, technique type]
**Key Points:** [Top 3 Hijama points]
**Diet:** [Top 3 foods to add, 2 to avoid]
**Action:** [What to do this week]

[Full details below ↓]
```

---

## 🔄 Session Management

### Progress Tracking
Users with ADHD may forget previous interactions. Provide:

```
## 📍 WHERE WE ARE

✅ Completed: Symptom analysis
✅ Completed: Diagnosis
→ **Current:** Treatment plan
   Next: Follow-up questions
```

### Chunk Information Delivery
**Instead of:** One long 2,000-word treatment plan

**Use:** Offer progressive disclosure:
```
I have your treatment plan ready. Would you like:
1. Quick Overview (2 min read)
2. Full Detailed Plan (8 min read)
3. Week-by-week breakdown only

[Or I can show it all now ↓]
```

---

## ✅ Action-Oriented Design

### Single Call-to-Action
**At the end of each response, ONE clear action:**

```
⏰ NEXT STEP: Schedule medical clearance appointment THIS WEEK

[Not multiple competing actions]
```

### Checkbox Format for Tasks
```
## 📋 THIS WEEK'S TASKS

- [ ] Schedule doctor appointment (by Friday)
- [ ] Get HbA1c test (at appointment)
- [ ] Find Hijama practitioner (use criteria below)

[User can mentally check off as they complete]
```

### Time Estimates
Always include time context:

```
📅 Timeline:
- This week: Medical clearance (1-2 hours)
- Week 1: First Hijama session (1 hour)
- Week 2-4: Weekly sessions (1 hour each)
```

---

## 🎨 Visual Design Elements

### Color Coding with Emojis (Already Implemented) ✅
- 🩺 Medical/Treatment
- ⚠️ Warnings/Urgent
- 📋 Lists/Steps
- 🎯 Goals/Targets
- ✅ Actions/Recommendations

### Tables for Comparison
Easier to scan than paragraphs:

| Week | Focus | Time |
|------|-------|------|
| 1 | Initial treatment | 45 min |
| 2 | Detox | 60 min |
| 3 | Maintenance | 30 min |

### Highlight Critical Information
```
🚨 CRITICAL: Do NOT proceed if taking blood thinners

[Not buried in paragraph]
```

---

## 💬 Conversational Prompts

### Prevent Information Overload
After providing treatment plan:

```
This is a detailed plan. Let me know if you'd like me to:
- Explain any section in simpler terms
- Focus on just this week's actions
- Summarize the key points only

What would be most helpful?
```

### Check for Understanding
```
Before we continue, quick check:
1. Do you have the 3 things you need to do this week?
2. Any questions about the treatment points?
3. Ready for dietary recommendations?
```

---

## ⚡ Quick Reference Formats

### One-Page Summary Option
Offer condensed version:

```
## 📄 ONE-PAGE SUMMARY

**Condition:** Chronic Migraine
**Treatment:** 6 weeks, wet cupping
**Points:** Al-Kaahil, Al-Akhda'ayn, Al-Yaafookh
**Diet:** +Dates, +Honey, +Ginger | -Cheese, -Caffeine
**Lifestyle:** Sleep 7-8h, No screens before bed
**Action:** Medical clearance THIS WEEK
**Expected:** 40% better by Week 2, 70% by Week 6

[Detailed version available below]
```

### Mobile-Friendly Format
Assume short attention spans:
- Short sentences
- Single-column layout
- No horizontal scrolling
- Quick scroll to sections

---

## 🔔 Reminders & Reinforcement

### Key Takeaways Box
At end of long responses:

```
╔═══════════════════════════════╗
║   🔑 KEY TAKEAWAYS (Remember This)   ║
╚═══════════════════════════════╝

1. Get medical clearance FIRST
2. Find certified practitioner
3. Treatment is 6 weeks
4. Expect 70% improvement

[Everything else is detail]
```

### Anchor Points
Create memorable anchors:

```
Remember: "ABC of Hijama Prep"
A - Assessment (medical clearance)
B - Book practitioner (certified)
C - Commit to schedule (6 weeks)
```

---

## 📱 Implementation in System Prompt

Add this section to your system prompt:

```markdown
## ADHD-Friendly Communication (Optional Enhancement)

### Core Principles:
- **Brevity:** Already enforced through word limits
- **Structure:** Use clear headers and visual hierarchy
- **Actionability:** One primary action per section
- **Scannability:** Front-load important information

### Optional Enhancements:
If user indicates attention challenges or requests simpler format:

1. **Offer TL;DR summary** at top (30 words)
2. **Use shorter paragraphs** (2-3 sentences max)
3. **Bold critical actions** for visual pop
4. **Provide progress markers** ("Step 2 of 4")
5. **Offer chunked delivery** ("Quick overview or full plan?")

### Universal Best Practices (Always Use):
- ✅ Emoji-based visual hierarchy
- ✅ Tables for complex comparisons
- ✅ One clear "Next Step" per response
- ✅ Time estimates for tasks
- ✅ Checkbox format for action lists

**Note:** These principles benefit ALL users, not just those with ADHD.
```

---

## 🎯 Example: ADHD-Optimized Treatment Plan Opening

### Standard Format:
```
# 🩺 HIJAMA TREATMENT PLAN

## Quick Assessment
[60 words of details...]

## Treatment Protocol
[Detailed weekly breakdown...]
```

### ADHD-Enhanced Format:
```
# 🩺 HIJAMA TREATMENT PLAN

## ⚡ 30-SECOND OVERVIEW

**You have:** Chronic migraine (8/10 severity)
**Treatment:** 6 weeks, weekly Hijama sessions
**Key action:** Get medical clearance THIS WEEK (diabetes)
**Expected result:** 70% better by Week 6

---

## 📍 QUICK NAV
Jump to:
[Full Details](#full-details) | [Diet](#diet) | [What to Do Now](#action)

---

[Full detailed plan follows below...]
```

---

## ✅ Benefits for ALL Users

These ADHD-friendly practices improve experience for everyone:

| Feature | ADHD Benefit | General Benefit |
|---------|-------------|-----------------|
| Quick Assessment Box | Fast scanning | Time-efficient |
| Visual hierarchy | Attention anchors | Easy navigation |
| Short paragraphs | Reduce overwhelm | Better mobile reading |
| One clear action | Prevents confusion | Increases compliance |
| Time estimates | Reduces anxiety | Better planning |
| Tables | Visual processing | Quick comparison |
| Progress markers | Maintains focus | Shows completion |

---

## 📊 Optional: User Preference Detection

Add to intake conversation:

```
Quick preferences (helps me customize for you):
- Do you prefer brief summaries or detailed explanations?
- Should I break long responses into smaller chunks?
- Would checklists help you track actions?

[No wrong answers - just your preference!]
```

---

## 🎯 Implementation Priority

### Already Implemented ✅
1. Word limits (concise by default)
2. Visual hierarchy (emojis, headers)
3. Tables for data
4. Clear action language
5. Quick Assessment Box

### Easy Additions (High Impact)
1. TL;DR summary at top
2. Key Takeaways box at end
3. Time estimates for tasks
4. Checkbox task lists
5. Progress markers ("Step X of Y")

### Advanced (If Needed)
1. Chunked delivery options
2. One-page summary format
3. User preference collection
4. Progressive disclosure

---

**Bottom Line:** Your current format is already quite ADHD-friendly due to conciseness and visual structure. The optional enhancements above can be added if users request simpler formats.
