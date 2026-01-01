# HijamaGPT 🌙

AI-Powered Hijama (Cupping Therapy) Treatment Advisor

## 📋 Project Overview

HijamaGPT is an intelligent AI agent that analyzes patient symptoms using authentic Islamic medicine literature and provides personalized, week-by-week Hijama (cupping therapy) treatment plans.

**Built with:**
- MindStudio (AI Agent Platform)
- RAG (Retrieval-Augmented Generation) with uploaded Hijama medical texts
- Gemini 2.0 Flash Lite (Cost-effective AI model)

---

## 📁 Project Files

### 1. **HIJAMAGPT_MINDSTUDIO_PROMPT.md** (28 KB)
Complete agent prompt to copy-paste into MindStudio.

**Contains:**
- Full agent personality and instructions
- RAG priority system (knowledge base first, then LLM)
- Conversation flow and patient data collection
- Week-by-week treatment plan format
- Medical safety guidelines and disclaimers
- Emergency red flag detection
- Edge case handling (pregnancy, children, etc.)

**Usage:** Copy entire content into MindStudio's "System Instructions"

---

### 2. **HIJAMAGPT_SAMPLE_TREATMENT_PLAN.md** (22 KB)
Example treatment plan template showing exact output format.

**Contains:**
- Complete migraine treatment example (8 weeks)
- Specific Hijama points (Al-Kaahil, Al-Akhda'ayn, etc.)
- Dietary recommendations (prophetic medicine)
- Spiritual healing components (Ruqyah, duas)
- Post-treatment care instructions
- Safety warnings and contraindications

**Usage:** Upload as sample to data source, reference format

---

### 3. **HIJAMAGPT_LANDING_PAGE_PROMPT.md** (300+ lines)
Complete landing page development prompt for Cursor/Windsurf.

**Contains:**
- Full design system (colors, typography, spacing)
- 11 section page structure with code examples
- Next.js 14 + TypeScript + Tailwind CSS specs
- Islamic design elements (patterns, Arabic text)
- Conversion optimization (multiple CTAs)
- SEO and accessibility guidelines
- Mobile-responsive specifications

**Usage:** Copy into Cursor/Windsurf to generate landing page code

---

## 🚀 Quick Start Guide

### Step 1: Build the AI Agent

1. Go to [MindStudio](https://mindstudio.ai)
2. Create new AI App
3. Open `HIJAMAGPT_MINDSTUDIO_PROMPT.md`
4. Copy ENTIRE content
5. Paste into MindStudio "System Instructions"
6. Configure:
   - Model: Gemini 2.0 Flash Lite (cheapest, $3-5/month)
   - Temperature: 0.3
   - Max tokens: 4000

### Step 2: Upload Knowledge Base

1. Go to "Data Sources" in MindStudio
2. Upload your Hijama medical textbooks (PDF/DOCX)
3. Configure RAG settings:
   - Similarity threshold: 0.75
   - Top K results: 5-10
   - Enable source attribution
   - Semantic search

### Step 3: Build Landing Page

1. Open Cursor or Windsurf
2. Create new Next.js project:
   ```bash
   npx create-next-app@latest hijamagpt-landing
   cd hijamagpt-landing
   ```
3. Open `HIJAMAGPT_LANDING_PAGE_PROMPT.md`
4. Copy entire content into Cursor chat
5. AI generates complete landing page!
6. Deploy to Vercel:
   ```bash
   vercel --prod
   ```

### Step 4: Connect Landing Page to Agent

In your landing page CTA buttons:
```tsx
<Button onClick={() => window.location.href = 'https://mindstudio.ai/your-agent-url'}>
  Start Free Consultation
</Button>
```

Or embed the chat:
```tsx
<iframe
  src="https://mindstudio.ai/embed/your-agent"
  className="w-full h-[600px]"
/>
```

---

## 🎯 Features

### AI Agent Features:
- ✅ Symptom analysis from patient input
- ✅ Disease diagnosis based on Hijama literature
- ✅ Week-by-week treatment protocols (8+ weeks)
- ✅ Specific Hijama cupping points with Arabic names
- ✅ Dietary recommendations (dates, honey, black seed)
- ✅ Spiritual healing (Ruqyah, Islamic duas)
- ✅ Safety warnings and contraindications
- ✅ Emergency red flag detection
- ✅ Source citation from knowledge base

### Landing Page Features:
- ✅ Modern Islamic medical aesthetic
- ✅ Arabic text and Islamic patterns
- ✅ Fully responsive (mobile-first)
- ✅ 6-7 conversion CTAs throughout
- ✅ Medical disclaimer section
- ✅ FAQ accordion
- ✅ Trust indicators
- ✅ SEO optimized

---

## 💰 Cost Breakdown

### AI Agent (Gemini 2.0 Flash Lite):
- **500 consultations/day:** $3.83/month
- **1,000 consultations/day:** $7.65/month
- **5,000 consultations/day:** $38.25/month

**Pricing:**
- Input: $0.07 per 1M tokens
- Output: $0.30 per 1M tokens

### Landing Page Hosting:
- **Vercel:** Free tier (personal projects)
- **Domain:** ~$10-15/year (hijamagpt.com)

**Total Monthly Cost:** $4-8/month for MVP! 🎉

---

## 📚 Knowledge Base Setup

### Required Documents:
Upload these to MindStudio data sources:

1. **Hijama Medical Textbooks**
   - Classical Islamic medicine texts
   - Modern Hijama practice guides
   - Treatment protocol manuals

2. **Specific Topics to Cover:**
   - Hijama points and locations
   - Conditions treatable with cupping
   - Week-by-week protocols
   - Dietary recommendations
   - Safety and contraindications
   - Post-treatment care

3. **Format:**
   - PDF (preferred)
   - DOCX/DOC
   - TXT (plain text)

### Chunking Strategy:
- Chunk by condition/topic
- Preserve chapter structure
- Include source metadata
- Maintain citations

---

## 🎨 Design System

### Color Palette:
```css
--islamic-green: #047857   /* Primary brand color */
--medical-teal: #0D9488    /* Clean, professional */
--gold-accent: #D97706     /* Elegance, tradition */
--deep-navy: #1e3a8a       /* Professionalism */
--warm-white: #FDFDFB      /* Background */
```

### Typography:
- **English:** Inter or Plus Jakarta Sans
- **Arabic:** Noto Naskh Arabic or Amiri

### Islamic Elements:
- Geometric patterns (subtle backgrounds)
- Crescent moon icon
- Arabic greetings (السلام عليكم)
- Respectful medical imagery

---

## ⚠️ Important Disclaimers

### Medical Disclaimer:
This AI provides **educational guidance** from traditional Islamic medicine literature. It does NOT:
- Diagnose medical conditions definitively
- Replace professional medical care
- Substitute licensed healthcare providers
- Handle medical emergencies

### Users MUST:
- ✓ Consult licensed medical doctor for diagnosis
- ✓ Work with certified Hijama practitioner
- ✓ Seek emergency care for severe symptoms
- ✓ Inform doctors about Hijama treatment

---

## 🧪 Testing Checklist

### Agent Testing:
- [ ] Upload Hijama books to knowledge base
- [ ] Test symptom input collection
- [ ] Verify RAG retrieval (searches books first)
- [ ] Check treatment plan format
- [ ] Test emergency condition deflection
- [ ] Verify medical disclaimers appear
- [ ] Test source citations work
- [ ] Check pregnancy/pediatric edge cases

### Landing Page Testing:
- [ ] Mobile responsive (all sections)
- [ ] All CTAs link correctly
- [ ] Arabic text displays properly
- [ ] Islamic patterns render
- [ ] Animations smooth
- [ ] Forms work
- [ ] Fast loading (<3 seconds)
- [ ] SEO meta tags present

---

## 📊 Success Metrics

### Track These KPIs:
- **Engagement:**
  - Consultation starts
  - Completion rate
  - Time spent on treatment plan

- **Knowledge Base:**
  - % queries answered from uploaded texts
  - % requiring LLM fallback
  - Source citation accuracy

- **Conversions:**
  - Landing page → consultation rate
  - Repeat users
  - User satisfaction ratings

- **Safety:**
  - Emergency deflections triggered
  - Contraindication warnings shown
  - Disclaimer view rate

---

## 🛣️ Roadmap

### Phase 1: MVP (Current)
- [x] MindStudio agent prompt
- [x] Sample treatment plan format
- [x] Landing page design prompt
- [ ] Deploy agent to MindStudio
- [ ] Upload Hijama knowledge base
- [ ] Build and deploy landing page

### Phase 2: Enhancements
- [ ] Image upload (show symptoms)
- [ ] Treatment calendar/reminders
- [ ] Progress tracking over weeks
- [ ] Multi-language support (Arabic, Urdu)
- [ ] Practitioner directory integration

### Phase 3: Scale
- [ ] Mobile app (iOS/Android)
- [ ] Video demonstrations
- [ ] Community features
- [ ] Affiliate program for practitioners
- [ ] Premium features

---

## 🤝 Contributing

Want to improve HijamaGPT?

**You can help by:**
- Uploading more authentic Hijama literature
- Testing the agent with real scenarios
- Providing feedback on treatment plans
- Reporting bugs or issues
- Suggesting new features
- Translating to other languages

---

## 📞 Support

### For Technical Issues:
- Check MindStudio documentation
- Review the prompt files in this repo
- Test with sample scenarios first

### For Medical Questions:
- Consult qualified medical professionals
- Work with certified Hijama practitioners
- Do NOT rely solely on AI guidance

---

## 📖 Additional Resources

### Learn More About Hijama:
- [Traditional Islamic Medicine]
- [Certified Hijama Practitioners]
- [Research on Cupping Therapy]

### Learn More About AI/RAG:
- [MindStudio Documentation](https://docs.mindstudio.ai)
- [Gemini API Guide](https://ai.google.dev/docs)
- [RAG Best Practices]

---

## 🌙 Islamic Prayer

**بسم الله الرحمن الرحيم**
In the name of Allah, the Most Gracious, the Most Merciful

**دعاء للشفاء** (Prayer for Healing):
*"اللهم رب الناس أذهب البأس، اشف أنت الشافي، لا شفاء إلا شفاؤك، شفاء لا يغادر سقماً"*

"O Allah, Lord of mankind, remove the harm, heal, You are the Healer. There is no healing but Your healing, a healing that leaves no disease."

**May this project be a means of benefit and healing for the Ummah. Ameen.** 🤲

---

## 📄 License

This project is open source and available for anyone to use for educational and beneficial purposes.

**Guidelines:**
- Use responsibly and ethically
- Maintain medical disclaimers
- Respect Islamic principles
- Do not misuse for harmful purposes
- Give credit where appropriate

---

## 🚀 Get Started Now!

1. Open `HIJAMAGPT_MINDSTUDIO_PROMPT.md`
2. Copy into MindStudio
3. Upload your Hijama books
4. Test with sample patients
5. Deploy and help people heal! 🌙

**بارك الله فيكم** (May Allah bless you)

---

**Built with ❤️ for the Muslim Ummah**
**الحمد لله** (All praise is due to Allah)
