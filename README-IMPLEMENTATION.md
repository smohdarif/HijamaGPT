# HijamaGPT Implementation Guide

## 📁 Final Files to Use (Implementation-Ready)

Use these files to configure your HijamaGPT assistant in MindStudio:

---

## 1. System Prompt (Main Configuration)

**File:** `system-prompt-CONCISE-FINAL.md`
**Where to use:** MindStudio system prompt configuration
**Size:** 1,800 words (53% shorter than original)
**Contains:**
- Core identity and role
- Knowledge base priority rules
- Safety & emergency protocols
- Output format standards
- Quick assessment format
- Citation requirements
- Contraindication categories
- Quality checklist

---

## 2. Diagnosis Prompt (Block #10: Generate Diagnosis)

**File:** `diagnosis-prompt-visual-format.md`
**Where to use:** MindStudio "Generate Diagnosis Analysis" block
**Max output:** 800 words
**Contains:**
- Patient summary format
- Diagnosis listing structure (max 3)
- Evidence quality indicators
- Safety concern format
- Urgency assessment
- Quick assessment box (60 words)

---

## 3. Treatment Plan Prompt (Block #13: Generate Treatment Plan)

**File:** `treatment-plan-prompt-FINAL.md`
**Where to use:** MindStudio "Create Plan - Background Message" block
**Max output:** 1,200 words
**Contains:**
- Quick assessment (60 words)
- Treatment protocol (300 words)
- Diet & lifestyle (200 words)
- Safety warnings (150 words)
- Next steps (100 words)
- Expected results (80 words)
- One-line disclaimer

---

## 4. Landing Page (UI/Frontend)

**File:** `landing-page-prompt.md`
**Where to use:** Website/app landing page
**Contains:**
- Welcome message design specs
- Feature highlights
- Color palette
- Layout structure
- Call-to-action elements

---

## 📊 Expected Output Sizes

| Component | Word Limit | Reading Time |
|-----------|-----------|--------------|
| **Quick Assessment** | 60 words | 5 seconds |
| **Diagnosis** | 800 words | 3-4 minutes |
| **Treatment Plan** | 1,200 words | 4-5 minutes |
| **Emergency Case** | 400 words | 1-2 minutes |
| **Total Consultation** | ~2,000 words | 8-10 minutes |

Compare to original: **13,000 words, 40+ minutes reading time**

**Improvement: 85% shorter, 75% faster to read**

---

## 📋 Implementation Checklist

### Step 1: System Configuration
- [ ] Copy `system-prompt-CONCISE-FINAL.md` into MindStudio system prompt
- [ ] Set model to Claude Sonnet 4.5
- [ ] Configure temperature: 0.7

### Step 2: Workflow Blocks

**Block #10 - Generate Diagnosis:**
- [ ] Copy prompt from `diagnosis-prompt-visual-format.md`
- [ ] Set max tokens: 2,000
- [ ] Save to variable: `{{diagnosis_analysis}}`

**Block #13 - Generate Treatment Plan:**
- [ ] Copy prompt from `treatment-plan-prompt-FINAL.md`
- [ ] Set max tokens: 3,000
- [ ] Save to variable: `{{treatment_plan}}`

### Step 3: Knowledge Base
- [ ] Upload Hijama medical literature PDFs
- [ ] Configure chunking (recommended: 500-1000 tokens per chunk)
- [ ] Enable source metadata (book names, chapters, pages)
- [ ] Test RAG queries for citation accuracy

### Step 4: Testing
- [ ] Test normal case (e.g., chronic migraine)
- [ ] Test emergency case (e.g., chest pain) - Should be brief
- [ ] Test diabetes case - Should flag for clearance
- [ ] Test missing data - Should request info
- [ ] Verify all outputs under word limits
- [ ] Check citations appear correctly

---

## 🎯 Quality Standards

Every output must have:
- ✅ Quick Assessment Box (60 words max)
- ✅ Sources cited with 📚 emoji
- ✅ Specific timelines ("within 3 days", "THIS WEEK")
- ✅ Specific quantities ("8 glasses (64oz)", not "plenty")
- ✅ Safety warnings if applicable
- ✅ One-line disclaimer at end only
- ✅ Under word limit for section
- ✅ No redundant information
- ✅ Transparency about knowledge source (RAG vs general knowledge)

### Knowledge Source Transparency

**When information IS in knowledge base:**
- Cite explicitly: "According to [Book Name], Chapter X..."

**When information is NOT in knowledge base:**
- State clearly: "While not in the uploaded Hijama literature, based on general cupping principles..."
- MAY use established medical facts, cupping principles, standard safety guidelines
- MUST be transparent about source
- MUST NOT hallucinate or invent information
- If uncertain, state honestly: "I don't have specific information about this."

---

## 📚 Reference Files (Backup/Comparison)

Keep these for reference but don't implement:

| File | Purpose | Size |
|------|---------|------|
| `system-prompt-complete.md` | Original verbose version | 3,800 words |
| `diagnosis-prompt-OLD-original.md` | Old diagnosis format | 1,800 words |
| `treatment-plan-prompt-concise.md` | Earlier draft | 2,500 words |
| `COMPARISON-system-prompts.md` | Before/after analysis | Reference |

---

## 🚨 Emergency Case Handling

**Special rule:** If urgency = CRITICAL, use shortened format:

**Maximum 400 words total**
- Quick Assessment: 60 words
- Emergency Message: 250 words
- One-line disclaimer: 20 words

**Skip these sections:**
- Diet & Lifestyle
- Expected Results
- Detailed treatment protocol

**Format:**
```
🚨 EMERGENCY - [Brief reason]

[Why urgent]

ACTION: [What to do immediately]

Hijama NOT appropriate until [condition resolved].

[Brief disclaimer]
```

---

## 📊 Performance Metrics

### Before (Original Verbose)
- System prompt: 3,800 words
- Diagnosis output: 1,500-2,000 words
- Treatment output: 10,000-12,000 words
- Total user reading: 13,000+ words
- Reading time: 40+ minutes

### After (Concise Final)
- System prompt: 1,800 words (53% shorter)
- Diagnosis output: 800 words (60% shorter)
- Treatment output: 1,200 words (88% shorter)
- Total user reading: 2,000 words (85% shorter)
- Reading time: 8-10 minutes (75% faster)

---

## 🔧 Troubleshooting

### If outputs are too long:
1. Check word limits enforced in prompts
2. Add "STRICT - MAXIMUM [X] WORDS" to section headers
3. Add quality checklist at end of prompt

### If citations missing:
1. Verify knowledge base has source metadata
2. Check RAG query returning book names
3. Ensure prompt says "ALWAYS cite with 📚"

### If emergency cases too long:
1. Verify prompt has special emergency rule (400 words max)
2. Check urgency detection logic working
3. Ensure emergency format skips non-essential sections

### If Quick Assessment too long:
1. Add strict "60 WORDS MAXIMUM" to prompt
2. Remove explanations from box
3. Use pipe separators: "Age: 40 | Gender: F"

---

## ✅ Success Criteria

Your implementation is successful when:
- ✅ All outputs under word limits
- ✅ Quick Assessment always ≤60 words
- ✅ Emergency cases ≤400 words
- ✅ Normal cases ≤1,200 words for treatment
- ✅ Citations appear with 📚 emoji
- ✅ Safety warnings always present
- ✅ Specific timelines/quantities used
- ✅ No redundant information
- ✅ Users can read full output in 8-10 minutes
- ✅ Visual format matches thyroid plan style

---

## 📞 Support

If you need to adjust prompts:
- Make changes to `*-FINAL.md` files
- Test with various cases
- Keep backups of working versions
- Document changes in version control

---

**Last Updated:** December 27, 2024
**Version:** 1.0 - Concise Final
**Status:** Ready for Implementation ✅
