# Landing Page Development Prompt for HijamaGPT

Copy this entire prompt into Cursor, Windsurf, or any AI coding tool to generate your landing page.

---

# 🎨 PROJECT: HijamaGPT Landing Page

## Overview
Create a modern, professional, conversion-optimized landing page for **HijamaGPT** - an AI-powered Hijama (cupping therapy) treatment advisor. The page should blend traditional Islamic medicine aesthetics with modern web design, establishing trust and credibility while being visually appealing and mobile-responsive.

---

## 🎯 Primary Goal
Convert visitors into users by:
1. Explaining what HijamaGPT does clearly
2. Building trust and credibility
3. Showing the value proposition
4. Making it easy to start a consultation
5. Addressing safety and medical concerns

---

## 🛠️ Technical Stack

### Recommended Technology:
- **Framework:** Next.js 14 (App Router) with TypeScript
- **Styling:** Tailwind CSS + shadcn/ui components
- **Animations:** Framer Motion
- **Icons:** Lucide React + Custom Islamic patterns
- **Fonts:**
  - Primary: Inter or Plus Jakarta Sans (modern, clean)
  - Arabic: Noto Naskh Arabic or Amiri (elegant, traditional)
- **Deployment:** Vercel (easy, fast)

### Alternative (Simpler):
- Plain HTML + Tailwind CSS + Alpine.js
- Host on Netlify or GitHub Pages

---

## 🎨 Design System

### Color Palette

**Primary Colors (Islamic/Medical):**
```css
--primary-green: #047857 (Islamic green - trust, healing)
--primary-teal: #0D9488 (medical, clean)
--gold-accent: #D97706 (elegance, tradition)
--deep-navy: #1e3a8a (professionalism)
```

**Neutral Colors:**
```css
--background: #FDFDFB (warm white, not stark)
--surface: #FFFFFF
--text-primary: #1F2937 (dark gray)
--text-secondary: #6B7280 (medium gray)
--text-muted: #9CA3AF (light gray)
```

**Semantic Colors:**
```css
--success: #10B981
--warning: #F59E0B
--error: #EF4444
--info: #3B82F6
```

### Typography

**Headings:**
- H1: 56px (mobile: 36px), font-weight: 700
- H2: 48px (mobile: 32px), font-weight: 700
- H3: 36px (mobile: 28px), font-weight: 600
- H4: 24px (mobile: 20px), font-weight: 600

**Body:**
- Large: 20px, line-height: 1.6
- Regular: 16px, line-height: 1.7
- Small: 14px, line-height: 1.5

### Spacing
- Section padding: 80px vertical (mobile: 48px)
- Component spacing: 24px
- Consistent 8px grid system

---

## 📐 Page Structure

### 1. Navigation Bar (Sticky)

**Layout:**
```
[Logo: HijamaGPT 🌙] ---- [Features] [How It Works] [About] [FAQ] ---- [Start Free Consultation →]
```

**Specifications:**
- Sticky on scroll with subtle shadow
- Logo: Text + crescent moon emoji or icon
- Links: Smooth scroll to sections
- CTA button: Prominent, contrasting color (teal/green)
- Mobile: Hamburger menu
- Background: Semi-transparent with backdrop blur when scrolled

**Code Structure:**
```tsx
<nav className="sticky top-0 z-50 bg-white/90 backdrop-blur-md border-b">
  <div className="container mx-auto px-4 py-4">
    {/* Logo, Links, CTA */}
  </div>
</nav>
```

---

### 2. Hero Section (Above the Fold)

**Layout:** Split layout (60/40)

**Left Side (60%):**
```
السلام عليكم ورحمة الله وبركاته
[Arabic greeting in elegant font, subtle, small]

[MAIN HEADLINE - Large, Bold]
Get Personalized Hijama Treatment Plans
Powered by Islamic Medicine & AI

[SUBHEADLINE - Medium, Gray]
HijamaGPT analyzes your symptoms using authentic Islamic medicine
literature and provides week-by-week cupping therapy protocols
tailored to your condition.

[TWO PROMINENT CTAs]
[🩺 Start Free Consultation] [📚 Learn About Hijama]

[TRUST INDICATORS - Small icons with text]
✓ Based on Authentic Literature
✓ Week-by-Week Treatment Plans
✓ Free Medical Guidance
✓ Privacy Protected
```

**Right Side (40%):**
```
[HERO IMAGE/ILLUSTRATION]
- Modern illustration of Hijama cups
- OR: Screenshot of the AI chat interface
- OR: Islamic geometric pattern with medical elements
- Subtle animation (float or fade-in)
```

**Background:**
- Subtle gradient: white to very light teal
- Islamic geometric pattern overlay (10% opacity)
- Smooth animated background (optional)

**Mobile:** Stack vertically, hero image smaller

**Code Example:**
```tsx
<section className="relative min-h-screen flex items-center bg-gradient-to-br from-white to-teal-50">
  {/* Islamic pattern background */}
  <div className="absolute inset-0 opacity-5">
    <IslamicPattern />
  </div>

  <div className="container mx-auto px-4 py-20 relative z-10">
    <div className="grid md:grid-cols-2 gap-12 items-center">
      {/* Left: Copy */}
      {/* Right: Visual */}
    </div>
  </div>
</section>
```

---

### 3. Problem Statement Section

**Purpose:** Establish why HijamaGPT is needed

**Layout:**
```
[SECTION TITLE - Center aligned]
The Challenge of Finding the Right Hijama Treatment

[THREE PROBLEM CARDS - Side by side, icons on top]

Card 1: ❓ Confusion
"Hard to know which Hijama points work for your condition"

Card 2: 📚 Information Overload
"Conflicting advice from multiple sources online"

Card 3: ⏰ No Guidance
"No structured treatment plan or week-by-week protocol"

[TRANSITION TEXT]
That's where HijamaGPT comes in →
```

**Styling:**
- Background: Light gray (--background)
- Cards: White with subtle shadow, hover effect
- Icons: Large, colorful (orange/teal)

---

### 4. Solution Section (How HijamaGPT Works)

**Layout:**
```
[SECTION TITLE - Center]
How HijamaGPT Works

[SUBHEADING]
Get Your Personalized Treatment Plan in 3 Simple Steps

[THREE STEPS - Horizontal with connecting line]

Step 1 [Icon: 📝 Clipboard]
━━━━━━━━━━━━━━━→

Step 2 [Icon: 🤖 AI Brain]
━━━━━━━━━━━━━━━→

Step 3 [Icon: 📋 Document]

[DETAILED STEP CARDS - Expandable or stacked]

STEP 1: Share Your Symptoms
"Tell us about your condition - age, symptoms, duration, medical history.
The more details, the better your treatment plan."

[Visual: Screenshot of input form]

STEP 2: AI Analysis
"HijamaGPT searches authentic Islamic medicine literature to understand
your condition and identify the most effective treatment approach."

[Visual: Animation of AI processing]

STEP 3: Get Your Personalized Plan
"Receive a comprehensive week-by-week Hijama protocol with specific
cupping points, dietary guidance, and lifestyle recommendations."

[Visual: Sample treatment plan preview]

[CTA]
[Start Your Free Consultation →]
```

**Styling:**
- Clean, spacious layout
- Steps numbered with large circles
- Progress line between steps
- Each step expands to show more detail
- Smooth animations on scroll

---

### 5. Features Section

**Layout:**
```
[SECTION TITLE]
Everything You Need for Hijama Treatment

[FEATURE GRID - 2x3 or 3x2 cards]

Feature 1: 🎯 Personalized Analysis
"AI analyzes your specific symptoms and medical history"

Feature 2: 📚 Evidence-Based
"All recommendations from authentic Hijama medical literature"

Feature 3: 📅 Week-by-Week Plans
"Detailed treatment protocols with timeline and milestones"

Feature 4: 📍 Specific Hijama Points
"Exact cupping locations with Arabic names and reasoning"

Feature 5: 🍽️ Diet & Lifestyle
"Prophetic medicine dietary guidance and lifestyle modifications"

Feature 6: 🤲 Spiritual Healing
"Islamic Ruqyah, duas, and spiritual practices for holistic healing"

Feature 7: ⚠️ Safety First
"Medical disclaimers, contraindications, and red flag detection"

Feature 8: 💬 Free Guidance
"Unlimited consultations, no credit card required"
```

**Styling:**
- Grid layout (4 columns desktop, 2 mobile)
- Cards with icon, title, description
- Hover effect: lift and shadow
- Icons: Colorful, large (48px)
- White background cards on light gray section

---

### 6. Sample Output / Preview Section

**Purpose:** Show users what they'll actually get

**Layout:**
```
[SECTION TITLE]
See What You'll Receive

[TABS OR ACCORDION]
Tab 1: Diagnosis & Analysis
Tab 2: Treatment Plan (Week-by-Week)
Tab 3: Dietary Recommendations
Tab 4: Safety Information

[PREVIEW PANEL - Large, bordered]
[Shows actual formatted treatment plan excerpt]

Example:
┌────────────────────────────────────┐
│ 🩺 HIJAMA TREATMENT PLAN          │
│                                    │
│ Patient: Female, 42                │
│ Condition: Migraine Headaches      │
│                                    │
│ WEEK 1 TREATMENT:                  │
│ Hijama Points:                     │
│ 1. Al-Kaahil (between shoulders)  │
│ 2. Al-Akhda'ayn (neck sides)      │
│                                    │
│ Dietary: 3-7 dates daily...       │
│ [See full example →]               │
└────────────────────────────────────┘

[CTA]
[Get Your Treatment Plan Free →]
```

**Styling:**
- Dark mode option for preview panel
- Code-like formatting for plan preview
- Copy-to-clipboard button
- Looks professional and medical

---

### 7. Trust & Credibility Section

**Layout:**
```
[SECTION TITLE]
Trusted Islamic Medicine Knowledge

[THREE TRUST PILLARS - Icons + Text]

📚 Authentic Sources
"Based on classical Islamic medicine texts and authentic
Hijama literature, not random internet advice"

👨‍⚕️ Expert-Reviewed
"Treatment protocols reviewed by certified Hijama practitioners
with years of experience"

🔒 Privacy Protected
"Your health information is private. We never store or share
your personal medical data"

[OPTIONAL: STATISTICS OR SOCIAL PROOF]
✓ 10,000+ consultations provided
✓ Based on 50+ authentic medical texts
✓ Covering 100+ common conditions
```

---

### 8. Medical Disclaimer Section (Important!)

**Layout:**
```
[SECTION TITLE - Center]
⚠️ Important Medical Information

[DISCLAIMER BOX - Bordered, prominent]

This AI provides educational guidance from traditional Islamic
medicine literature. It does NOT replace professional medical care.

You MUST:
✓ Consult a licensed doctor for proper diagnosis
✓ Work with certified Hijama practitioner for treatment
✓ Seek emergency care for severe symptoms
✓ Inform your doctor about any Hijama treatment

HijamaGPT is an educational tool, not a licensed medical
professional. Use this information responsibly and always
prioritize your health and safety.

[Learn More About Safety →]
```

**Styling:**
- Yellow/orange border (warning color)
- Icon: ⚠️ prominent
- Easy to read, not scary
- Balance between legal protection and user-friendliness

---

### 9. FAQ Section

**Layout:**
```
[SECTION TITLE]
Frequently Asked Questions

[ACCORDION - Questions expand/collapse]

Q: Is HijamaGPT free to use?
A: Yes! Completely free, no credit card required, unlimited consultations.

Q: How accurate is the AI diagnosis?
A: HijamaGPT provides educational guidance based on symptom matching
with Islamic medicine literature. Always confirm with a medical doctor.

Q: What conditions can Hijama treat?
A: Hijama is used for headaches, back pain, digestive issues, stress,
and many other conditions. The AI will tell you if Hijama is appropriate.

Q: Is it safe?
A: When performed by qualified practitioners with proper sterilization,
Hijama is very safe. HijamaGPT includes all safety warnings.

Q: Do I need to be Muslim to use this?
A: No! While based on Islamic medicine, HijamaGPT helps anyone
interested in traditional cupping therapy.

Q: How long does a consultation take?
A: 2-5 minutes to input your symptoms, instant AI analysis and plan.

Q: Can I use this instead of seeing a doctor?
A: NO. This is educational guidance only. Always see a doctor for
diagnosis and treatment decisions.

Q: How do I find a Hijama practitioner?
A: The AI provides guidance on what to look for in a qualified
practitioner and questions to ask.

[SEE MORE FAQS →]
```

**Styling:**
- Clean accordion (+ / - icons)
- Smooth animations
- Good spacing between questions
- Highlight common questions

---

### 10. Final CTA Section (Conversion Focused)

**Layout:**
```
[FULL-WIDTH SECTION - Gradient background with Islamic pattern]

[HEADLINE - Large, White text]
Ready to Start Your Healing Journey?

[SUBHEADLINE]
Get your personalized Hijama treatment plan in minutes.
Free, private, and based on authentic Islamic medicine.

[LARGE CTA BUTTON]
[🩺 Start Free Consultation Now]

[TRUST BADGES BELOW]
✓ No credit card required
✓ 100% Free forever
✓ Privacy protected
✓ Instant results

[ALTERNATIVE LINK]
Have questions? [Contact us →]
```

**Styling:**
- Eye-catching gradient (teal to green)
- White text on dark background
- Large, prominent button (different color - orange/gold)
- Animated pattern background
- This section should convert!

---

### 11. Footer

**Layout:**
```
[FOUR COLUMNS]

Column 1: About
- About HijamaGPT
- How It Works
- Medical Disclaimer
- Privacy Policy

Column 2: Resources
- Learn About Hijama
- Find a Practitioner
- FAQs
- Blog (if applicable)

Column 3: Support
- Contact Us
- Report an Issue
- Feedback
- Terms of Service

Column 4: Connect
[Social media icons if applicable]
[Email newsletter signup]

[BOTTOM BAR]
© 2025 HijamaGPT. Built with ❤️ for the Ummah.
Islamic medicine guidance for everyone.

[ARABIC FOOTER]
بارك الله فيكم
```

**Styling:**
- Dark background (navy or deep teal)
- White text
- Clean, organized
- Links with hover effects
- Islamic pattern subtle background

---

## 🎭 Animations & Interactions

### On Page Load:
1. Fade in hero content (stagger children)
2. Slide in from left (headline)
3. Slide in from right (hero image)
4. Buttons: Pop in with slight bounce

### On Scroll (Intersection Observer):
1. Section titles: Fade up
2. Feature cards: Stagger fade-in (delay 100ms each)
3. Step cards: Slide in from left/right alternating
4. Statistics: Count-up animation

### Hover Effects:
1. Buttons: Lift slightly, shadow increase
2. Feature cards: Lift + shadow
3. Links: Underline animation
4. Images: Slight zoom

### Micro-interactions:
1. CTA buttons: Pulse animation (subtle)
2. Icons: Bounce on hover
3. Accordion: Smooth height transition
4. Tabs: Slide indicator

**Use Framer Motion for smooth animations:**
```tsx
<motion.div
  initial={{ opacity: 0, y: 20 }}
  animate={{ opacity: 1, y: 0 }}
  transition={{ duration: 0.6 }}
>
  {content}
</motion.div>
```

---

## 📱 Responsive Design

### Breakpoints:
- Mobile: < 640px
- Tablet: 640px - 1024px
- Desktop: > 1024px
- Wide: > 1440px

### Mobile Optimizations:
1. Stack all horizontal layouts vertically
2. Larger touch targets (min 44px)
3. Simplified navigation (hamburger menu)
4. Condensed sections (reduce padding)
5. Single column feature grid
6. Larger fonts for readability
7. Thumb-friendly CTA buttons (bottom of screen)

### Key Mobile Changes:
```css
/* Desktop: 2 columns */
.feature-grid { grid-template-columns: repeat(2, 1fr); }

/* Mobile: 1 column */
@media (max-width: 640px) {
  .feature-grid { grid-template-columns: 1fr; }
}
```

---

## 🎨 Visual Elements to Include

### Islamic Geometric Patterns:
1. Background overlays (subtle, 5-10% opacity)
2. Section dividers
3. Decorative borders
4. Behind text elements

**Resources:**
- Use SVG patterns
- Keep it subtle, not overwhelming
- Colors: Gold (#D97706) or Teal (#0D9488)

### Icons:
1. Lucide React icons for UI elements
2. Medical icons (stethoscope, heart, etc.)
3. Islamic symbols (crescent moon, geometric patterns)
4. Custom Hijama cup illustrations

### Images/Illustrations:
1. Hero section: Modern medical illustration
2. Hijama cups (3D or illustrated)
3. Treatment process visualization
4. Respectful, professional medical imagery

**Important:** No photos of people receiving treatment (privacy/modesty)

---

## 💻 Code Structure

### File Organization:
```
/app
  /page.tsx (main landing page)
  /layout.tsx (root layout)
  /globals.css (global styles)

/components
  /landing
    /Hero.tsx
    /Navigation.tsx
    /Features.tsx
    /HowItWorks.tsx
    /Testimonials.tsx
    /FAQ.tsx
    /CTA.tsx
    /Footer.tsx
  /ui (shadcn components)
    /button.tsx
    /card.tsx
    /accordion.tsx
  /patterns
    /IslamicPattern.tsx

/lib
  /utils.ts

/public
  /images
  /icons
```

### Component Example (Hero):
```tsx
import { Button } from '@/components/ui/button'
import { motion } from 'framer-motion'
import IslamicPattern from '@/components/patterns/IslamicPattern'

export function Hero() {
  return (
    <section className="relative min-h-screen flex items-center bg-gradient-to-br from-white to-teal-50">
      {/* Background pattern */}
      <div className="absolute inset-0 opacity-5">
        <IslamicPattern />
      </div>

      <div className="container mx-auto px-4 py-20 relative z-10">
        <div className="grid md:grid-cols-2 gap-12 items-center">
          {/* Left: Content */}
          <motion.div
            initial={{ opacity: 0, x: -20 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ duration: 0.6 }}
          >
            {/* Arabic greeting */}
            <p className="text-sm text-gray-600 mb-4 font-arabic">
              السلام عليكم ورحمة الله وبركاته
            </p>

            {/* Main headline */}
            <h1 className="text-5xl md:text-6xl font-bold text-gray-900 mb-6 leading-tight">
              Get Personalized Hijama Treatment Plans
              <span className="text-teal-600"> Powered by Islamic Medicine & AI</span>
            </h1>

            {/* Subheadline */}
            <p className="text-xl text-gray-600 mb-8 leading-relaxed">
              HijamaGPT analyzes your symptoms using authentic Islamic medicine
              literature and provides week-by-week cupping therapy protocols
              tailored to your condition.
            </p>

            {/* CTAs */}
            <div className="flex flex-col sm:flex-row gap-4">
              <Button size="lg" className="bg-teal-600 hover:bg-teal-700 text-white">
                🩺 Start Free Consultation
              </Button>
              <Button size="lg" variant="outline">
                📚 Learn About Hijama
              </Button>
            </div>

            {/* Trust indicators */}
            <div className="mt-8 grid grid-cols-2 gap-4 text-sm text-gray-600">
              <div className="flex items-center gap-2">
                <span className="text-green-600">✓</span>
                Based on Authentic Literature
              </div>
              <div className="flex items-center gap-2">
                <span className="text-green-600">✓</span>
                Week-by-Week Plans
              </div>
              <div className="flex items-center gap-2">
                <span className="text-green-600">✓</span>
                Free Medical Guidance
              </div>
              <div className="flex items-center gap-2">
                <span className="text-green-600">✓</span>
                Privacy Protected
              </div>
            </div>
          </motion.div>

          {/* Right: Visual */}
          <motion.div
            initial={{ opacity: 0, x: 20 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ duration: 0.6, delay: 0.2 }}
            className="relative"
          >
            {/* Placeholder for hero image/illustration */}
            <div className="aspect-square rounded-3xl bg-gradient-to-br from-teal-100 to-green-100 flex items-center justify-center">
              {/* Add actual image/illustration here */}
              <div className="text-6xl">🩺</div>
            </div>
          </motion.div>
        </div>
      </div>
    </section>
  )
}
```

---

## 🔗 Integration with MindStudio Agent

### CTA Button Action:
When user clicks "Start Free Consultation":

**Option 1: Redirect to MindStudio**
```tsx
<Button onClick={() => window.location.href = 'https://mindstudio.ai/your-agent'}>
  Start Free Consultation
</Button>
```

**Option 2: Embed Chat Interface**
```tsx
// Use iframe or MindStudio embed code
<iframe
  src="https://mindstudio.ai/embed/your-agent"
  className="w-full h-[600px] rounded-lg"
/>
```

**Option 3: Modal/Overlay**
```tsx
// Open chat in modal on same page
<Dialog>
  <DialogTrigger>Start Consultation</DialogTrigger>
  <DialogContent className="max-w-4xl">
    {/* Embedded chat interface */}
  </DialogContent>
</Dialog>
```

---

## 📊 Conversion Optimization

### Above the Fold:
- Clear value proposition
- Prominent CTA (2 buttons)
- Trust indicators immediately visible
- No scrolling needed to understand purpose

### Multiple CTAs:
- Navigation: 1 CTA
- Hero: 2 CTAs
- After "How It Works": 1 CTA
- After Features: 1 CTA
- Final section: 1 major CTA
- Total: 6-7 opportunities to convert

### Trust Building:
- Medical disclaimer prominent
- Safety information visible
- Authentic sources emphasized
- Privacy statements
- Professional design

### Urgency (Subtle):
- "Free Forever" messaging
- "Instant Results"
- "Start Now" language
- But not pushy or salesy

---

## 🧪 A/B Testing Ideas

### Version A vs B:
1. Headline: "Get Hijama Treatment Plans" vs "Heal Naturally with Hijama"
2. CTA: "Start Consultation" vs "Get My Treatment Plan"
3. Hero image: Illustration vs Screenshot
4. Color scheme: Green primary vs Teal primary

---

## ✅ Quality Checklist

Before launch:
- [ ] Mobile responsive (test on real devices)
- [ ] All links work
- [ ] CTAs lead to correct destinations
- [ ] Images optimized (WebP format, lazy loading)
- [ ] Fast loading (<3 seconds)
- [ ] Accessibility (ARIA labels, keyboard navigation)
- [ ] SEO optimized (meta tags, Open Graph)
- [ ] Medical disclaimer visible
- [ ] Islamic elements respectful and accurate
- [ ] Arabic text displays correctly
- [ ] Cross-browser tested (Chrome, Safari, Firefox)
- [ ] Analytics integrated (optional)

---

## 🚀 Deployment Checklist

### Environment Setup:
```bash
# Install dependencies
npm install

# Run development server
npm run dev

# Build for production
npm run build

# Deploy to Vercel
vercel --prod
```

### Custom Domain:
1. Buy domain: hijamagpt.com or .health
2. Configure DNS in Vercel
3. SSL certificate (automatic with Vercel)

### Performance:
- Enable image optimization
- Use CDN for assets
- Minimize JavaScript bundle
- Implement code splitting

---

## 📝 Copy & Content Tips

### Writing Style:
- Clear and simple language
- No medical jargon (or explain it)
- Benefit-focused (what user gets)
- Respectful Islamic terminology
- Professional but warm tone

### Keywords for SEO:
- Hijama treatment
- Cupping therapy
- Islamic medicine
- Traditional healing
- Natural remedies
- AI health advisor

### Call-to-Action Language:
✅ Good:
- "Start Your Free Consultation"
- "Get Your Treatment Plan"
- "Discover Your Hijama Protocol"

❌ Avoid:
- "Click Here"
- "Submit"
- "Enter"

---

## 🎁 Bonus Features (Optional)

### 1. Testimonials Section:
```
[What Users Say]
"Got a clear treatment plan for my chronic headaches in minutes!"
- Sarah M.

"Finally, structured Hijama guidance based on real Islamic medicine"
- Ahmed K.
```

### 2. Statistics Counter:
```
[Animated numbers on scroll]
10,000+ Consultations
50+ Medical Texts
100+ Conditions Covered
```

### 3. Comparison Table:
```
Traditional Way vs HijamaGPT
- Hours of research → 5 minutes
- Conflicting advice → Clear protocol
- Generic tips → Personalized plan
```

### 4. Video Explainer:
- 1-2 minute video explaining HijamaGPT
- Hosted on YouTube or embedded
- Play button in hero section

### 5. Live Chat Support:
- Small chat widget (bottom right)
- Answer pre-sales questions
- Build trust

---

## 🔍 SEO Optimization

### Meta Tags:
```html
<head>
  <title>HijamaGPT - AI-Powered Hijama Treatment Plans | Islamic Medicine</title>
  <meta name="description" content="Get personalized Hijama cupping therapy treatment plans powered by AI and authentic Islamic medicine literature. Free, instant, and evidence-based." />

  <!-- Open Graph -->
  <meta property="og:title" content="HijamaGPT - Hijama Treatment Plans" />
  <meta property="og:description" content="AI-powered Hijama guidance based on Islamic medicine" />
  <meta property="og:image" content="/og-image.jpg" />

  <!-- Twitter -->
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="HijamaGPT" />
</head>
```

### Structured Data:
```json
{
  "@context": "https://schema.org",
  "@type": "MedicalWebPage",
  "name": "HijamaGPT",
  "description": "AI-powered Hijama treatment advisor",
  "url": "https://hijamagpt.com"
}
```

---

## 🎯 Final Prompt Summary

### To the AI Coding Tool (Cursor/Windsurf):

```
Create a modern, professional landing page for HijamaGPT using Next.js 14,
TypeScript, and Tailwind CSS.

The page should:
1. Blend Islamic medicine aesthetics with modern web design
2. Be fully responsive (mobile-first)
3. Include smooth animations (Framer Motion)
4. Have a conversion-focused structure with multiple CTAs
5. Include all sections detailed above
6. Use the specified color palette (Islamic green, teal, gold accents)
7. Be accessible and SEO-optimized
8. Load fast (<3 seconds)

Key sections to include:
- Sticky navigation with CTA
- Hero section (split layout)
- Problem statement
- How it works (3 steps)
- Features grid (8 features)
- Sample output preview
- Trust & credibility
- Medical disclaimer
- FAQ accordion
- Final CTA section
- Footer

Use shadcn/ui components for UI elements.
Add Islamic geometric patterns as subtle background elements.
Include Arabic text for greetings and footer.
Make all CTAs lead to a MindStudio embed URL.

Generate complete, production-ready code with proper TypeScript types,
responsive design, and smooth animations.
```

---

## 🎨 Design Inspiration

Look at these for reference:
1. **Modern SaaS:** Linear.app (clean, minimal)
2. **Medical:** Headspace.com (trustworthy, calm)
3. **Islamic:** Qalbox.com (respectful aesthetics)
4. **AI Product:** Perplexity.ai (modern, tech-forward)

---

## ✨ Ready to Build!

**Copy this entire prompt and paste into Cursor/Windsurf/v0.dev with:**

"Build this landing page for HijamaGPT following all specifications above.
Use Next.js 14, TypeScript, Tailwind CSS, and Framer Motion.
Make it production-ready, fully responsive, and conversion-optimized."

The AI will generate all the code you need! 🚀

**بارك الله فيك** (May Allah bless you)
