# HijamaGPT Custom Input Interface Prompt
## For MindStudio User Input Component

---

## 🎯 Project Overview

Create a beautiful, multi-step custom input interface for **HijamaGPT** that collects patient symptoms and medical information before starting the AI consultation. This interface will be the first thing users see when they click "Start Free Consultation."

**Environment:** MindStudio React component (single `App.tsx` file)
**Style:** Islamic medicine aesthetic with modern, medical professionalism
**Goal:** Collect comprehensive patient data in a user-friendly, non-intimidating way

---

## 📋 Information to Collect

### Step 1: Basic Information (Required)
1. **Age** (number input, 1-120)
2. **Gender** (select: Male / Female / Prefer not to say)
3. **Main Symptoms** (large text area, placeholder: "e.g., severe headaches, back pain, fatigue...")
4. **How long have you had these symptoms?** (select dropdown)
   - Less than 1 week
   - 1-2 weeks
   - 2-4 weeks
   - 1-3 months
   - 3-6 months
   - 6-12 months
   - More than 1 year

### Step 2: Symptom Details (Required)
5. **Severity Level** (slider 1-10 with labels)
   - 1-3: Mild
   - 4-6: Moderate
   - 7-9: Severe
   - 10: Unbearable

6. **When do symptoms occur?** (checkboxes, multiple selection)
   - Morning
   - Afternoon
   - Evening
   - Night
   - After eating
   - During stress
   - Constant

7. **Location of symptoms** (if applicable)
   - Text input with placeholder: "e.g., temples, lower back, stomach..."

### Step 3: Medical History (Optional but Recommended)
8. **Previous treatments tried** (text area)
   - Placeholder: "Any medications, therapies, or treatments you've tried?"

9. **Current medications** (text area)
   - Placeholder: "List any medications you're currently taking"

10. **Existing medical conditions** (text area)
    - Placeholder: "e.g., diabetes, hypertension, asthma..."

11. **Family history** (text area)
    - Placeholder: "Any similar conditions in your family?"

### Step 4: Critical Parameters (High Impact - Optional)
12. **Visa/Immigration Status** (select)
    - Not applicable
    - H-1B
    - L-1
    - OPT
    - Green Card
    - Citizen
    - Other

13. **If Green Card holder, when did you get it?** (conditional, shows only if "Green Card" selected)
    - Less than 3 months ago
    - 3-6 months ago
    - 6-12 months ago
    - More than 1 year ago

14. **Work/Lifestyle** (select)
    - Sedentary (mostly sitting)
    - Moderately active
    - Very active
    - Physical labor

15. **Stress Level** (slider 1-10)
    - 1-3: Low stress
    - 4-6: Moderate stress
    - 7-10: High stress

16. **Sleep Quality** (select)
    - Poor (less than 4 hours)
    - Fair (4-6 hours)
    - Good (6-8 hours)
    - Excellent (8+ hours)

### Step 5: Consent & Disclaimers (Required)
17. **Medical Disclaimer Acknowledgment** (checkbox, required)
    - "I understand this is educational guidance and not medical advice. I will consult with qualified medical professionals."

18. **Privacy Acknowledgment** (checkbox, required)
    - "I understand my information will be processed by AI to generate treatment guidance."

19. **Email (Optional)** for saving results
    - Email input field
    - Checkbox: "Email me my treatment plan"

---

## 🎨 Design System

### Color Palette
```css
/* Primary Colors */
--islamic-green: #047857
--medical-teal: #0D9488
--gold-accent: #D97706
--deep-navy: #1e3a8a

/* Neutral */
--background: #FDFDFB
--card-bg: #FFFFFF
--text-primary: #1F2937
--text-secondary: #6B7280
--border: #E5E7EB

/* Status Colors */
--success: #10B981
--warning: #F59E0B
--error: #EF4444
```

### Typography
- **Font Family:**
  - Primary: 'Inter', sans-serif (or system font)
  - Arabic: 'Noto Naskh Arabic', serif (for Arabic text)
- **Headings:**
  - H1: 32px, font-weight 700
  - H2: 24px, font-weight 600
  - H3: 20px, font-weight 600
- **Body:** 16px, line-height 1.6
- **Small:** 14px

### Spacing
- Section padding: 24px
- Input spacing: 16px
- Button padding: 12px 24px

---

## 📐 UI Structure

### Multi-Step Form Layout

```
┌─────────────────────────────────────────────────┐
│ [Progress Bar: ●●●○○ Step 3 of 5]             │
├─────────────────────────────────────────────────┤
│                                                 │
│  [Small Arabic Text: بسم الله الرحمن الرحيم]    │
│                                                 │
│  [Large Heading]                                │
│  Tell us about your symptoms                    │
│                                                 │
│  [Subheading - gray text]                       │
│  This helps us provide the most accurate        │
│  Hijama treatment guidance                      │
│                                                 │
│  ┌───────────────────────────────────────┐     │
│  │ [Input Field with Icon]               │     │
│  │ 📝 What symptoms are you experiencing? │     │
│  │ [Large text area]                      │     │
│  └───────────────────────────────────────┘     │
│                                                 │
│  ┌───────────────────────────────────────┐     │
│  │ [Dropdown with Icon]                   │     │
│  │ ⏰ How long have you had these?        │     │
│  │ [Select dropdown]                      │     │
│  └───────────────────────────────────────┘     │
│                                                 │
│  [Skip this step →]    [← Back]  [Next →]      │
│                                                 │
└─────────────────────────────────────────────────┘
```

### Step Progress Indicator
```
Step 1: Basic Info ━━━━━> Step 2: Symptoms ━━━━━> Step 3: History ━━━━━> Step 4: Lifestyle ━━━━━> Step 5: Consent
   ●                         ●                        ●                      ○                      ○
```

---

## 🎯 Component Specifications

### Progress Bar Component
```tsx
// At top of each step
<div className="progress-bar">
  <div className="steps">
    {[1, 2, 3, 4, 5].map(step => (
      <div key={step} className={`step ${currentStep >= step ? 'active' : ''}`}>
        {currentStep > step ? '✓' : step}
      </div>
    ))}
  </div>
  <p className="step-label">Step {currentStep} of 5</p>
</div>
```

**Styling:**
- Active steps: Islamic green (#047857)
- Completed steps: Success green with checkmark
- Inactive steps: Light gray
- Connecting lines between steps

### Input Fields

**Text Input:**
```tsx
<div className="input-group">
  <label className="input-label">
    <span className="icon">📝</span>
    What symptoms are you experiencing?
  </label>
  <textarea
    className="input-field large"
    placeholder="e.g., severe headaches at temples, dizziness, family history of migraines"
    rows={4}
  />
  <p className="input-hint">The more details you provide, the better your treatment plan</p>
</div>
```

**Styling:**
- Border: 2px solid #E5E7EB
- Focus: Border color changes to #0D9488 (teal)
- Padding: 12px 16px
- Border radius: 8px
- Icon: 24px, positioned left
- Hint text: 14px, gray, below input

**Slider Component:**
```tsx
<div className="slider-group">
  <label className="input-label">
    <span className="icon">📊</span>
    Rate your symptom severity
  </label>
  <div className="slider-container">
    <input type="range" min="1" max="10" value={severity} />
    <div className="slider-labels">
      <span>1 (Mild)</span>
      <span>5 (Moderate)</span>
      <span>10 (Unbearable)</span>
    </div>
  </div>
  <div className="slider-value">
    Current: <strong>{severity}/10</strong>
  </div>
</div>
```

**Styling:**
- Track: Light gray background
- Fill: Gradient from green (low) to red (high)
- Thumb: Large circle, teal color
- Labels: Below slider, 14px gray

**Checkbox Group:**
```tsx
<div className="checkbox-group">
  <label className="input-label">
    <span className="icon">🕐</span>
    When do symptoms occur? (Select all that apply)
  </label>
  <div className="checkbox-options">
    {['Morning', 'Afternoon', 'Evening', 'Night', 'After eating', 'During stress', 'Constant'].map(time => (
      <label key={time} className="checkbox-option">
        <input type="checkbox" value={time} />
        <span className="checkbox-label">{time}</span>
      </label>
    ))}
  </div>
</div>
```

**Styling:**
- Grid layout: 2 columns on desktop, 1 on mobile
- Each option: Card style with border
- Checked state: Background teal, white text
- Hover: Lift effect with shadow

**Select Dropdown:**
```tsx
<div className="input-group">
  <label className="input-label">
    <span className="icon">⏰</span>
    How long have you had these symptoms?
  </label>
  <select className="select-field">
    <option value="">Select duration...</option>
    <option value="<1week">Less than 1 week</option>
    <option value="1-2weeks">1-2 weeks</option>
    <option value="2-4weeks">2-4 weeks</option>
    <option value="1-3months">1-3 months</option>
    <option value="3-6months">3-6 months</option>
    <option value="6-12months">6-12 months</option>
    <option value=">1year">More than 1 year</option>
  </select>
</div>
```

**Styling:**
- Same as text input
- Dropdown arrow: Custom teal color
- Options: Good spacing, readable

### Navigation Buttons

```tsx
<div className="navigation-buttons">
  <button className="btn-secondary" onClick={handleBack}>
    ← Back
  </button>

  {currentStep < 5 && (
    <button className="btn-skip" onClick={handleSkip}>
      Skip this step →
    </button>
  )}

  <button className="btn-primary" onClick={handleNext}>
    {currentStep === 5 ? 'Get My Treatment Plan 🩺' : 'Next →'}
  </button>
</div>
```

**Button Styles:**

**Primary Button (Next/Submit):**
- Background: Gradient from #047857 to #0D9488
- Color: White
- Padding: 14px 32px
- Border radius: 8px
- Font weight: 600
- Font size: 16px
- Hover: Lift + shadow
- Final step: Larger, more prominent

**Secondary Button (Back):**
- Background: White
- Border: 2px solid #E5E7EB
- Color: #6B7280
- Hover: Border color changes to teal

**Skip Button:**
- Background: Transparent
- Color: #6B7280
- Text style: Underline on hover
- Less prominent

---

## 📱 Responsive Design

### Desktop (> 768px)
- Max width: 700px, centered
- Two-column layout for checkboxes
- Large, spacious inputs

### Mobile (< 768px)
- Full width with 16px padding
- Single column layout
- Larger touch targets (min 44px height)
- Stack navigation buttons vertically on very small screens

---

## 🎨 Visual Enhancements

### Islamic Geometric Pattern Background
```tsx
// Subtle background pattern overlay
<div className="form-background">
  <div className="pattern-overlay" />
  {/* Pattern: Repeating Islamic star pattern at 5% opacity */}
</div>
```

### Arabic Greeting (Top of Form)
```tsx
<p className="arabic-greeting">
  بسم الله الرحمن الرحيم
</p>
<p className="arabic-translation">
  (In the name of Allah, the Most Gracious, the Most Merciful)
</p>
```

**Styling:**
- Arabic: Larger font, elegant serif (Amiri or Noto Naskh Arabic)
- Translation: Smaller, italic, gray
- Center aligned
- Top of form

### Emoji Icons
Use contextual emojis for each section:
- 📝 Symptoms description
- ⏰ Duration
- 📊 Severity
- 📍 Location
- 💊 Medications
- 🏥 Medical history
- 🩺 Final submission

### Loading State (When Submitting)
```tsx
<div className="loading-overlay">
  <div className="spinner" />
  <p>Analyzing your symptoms using Islamic medicine literature...</p>
  <p className="arabic-small">الصبر مفتاح الفرج</p>
  <p className="translation-small">(Patience is the key to relief)</p>
</div>
```

**Styling:**
- Overlay: Semi-transparent background
- Spinner: Animated teal circle
- Text: Centered, white or dark depending on background

---

## ⚠️ Validation & Error Handling

### Required Field Validation
```tsx
// Show error message below input if required field is empty
{errors.symptoms && (
  <p className="error-message">
    ⚠️ Please describe your symptoms to continue
  </p>
)}
```

**Error Styling:**
- Color: #EF4444 (red)
- Border: Changes to red
- Icon: ⚠️ warning triangle
- Message: Below input, 14px

### Field-Specific Validation

**Age:**
- Range: 1-120
- Error: "Please enter a valid age between 1 and 120"

**Symptoms:**
- Min length: 10 characters
- Error: "Please provide more details about your symptoms"

**Email (if provided):**
- Valid email format
- Error: "Please enter a valid email address"

**Checkboxes (Disclaimer):**
- Must be checked to submit
- Error: "Please acknowledge the medical disclaimer to continue"

### Success Indicators
- ✓ Checkmark next to completed steps
- Green border on validated inputs
- Smooth transitions between steps

---

## 🎯 Step-by-Step Flow

### Step 1: Basic Information
**Title:** "Let's Start with Basic Information"
**Subtitle:** "This helps us personalize your Hijama treatment plan"

**Fields:**
1. Age (number input)
2. Gender (select)
3. Main symptoms (large text area)
4. Duration (select dropdown)

**Validation:** All required

**CTA:** "Next: Tell us more about your symptoms →"

---

### Step 2: Symptom Details
**Title:** "Help Us Understand Your Condition Better"
**Subtitle:** "The more specific you are, the better your treatment plan"

**Fields:**
1. Severity slider (1-10)
2. When symptoms occur (checkboxes)
3. Location of symptoms (text input)

**Validation:** Severity required, others optional

**CTA:** "Next: Your medical history →"

---

### Step 3: Medical History
**Title:** "Your Medical Background"
**Subtitle:** "Optional but helps us provide safer recommendations"

**Icon:** 🏥

**Fields:**
1. Previous treatments tried (text area)
2. Current medications (text area)
3. Existing medical conditions (text area)
4. Family history (text area)

**Note:** All optional with clear "You can skip this step" message

**CTA:** "Next: Lifestyle factors →" or "Skip this step →"

---

### Step 4: Lifestyle & Additional Factors
**Title:** "A Few More Details"
**Subtitle:** "These factors can significantly impact your treatment plan"

**Fields:**
1. Work/Lifestyle activity level (select)
2. Stress level (slider 1-10)
3. Sleep quality (select)
4. Visa status (select) - with info icon explaining why this matters
5. Green Card timing (conditional, only if applicable)

**Note:** All optional

**CTA:** "Next: Review and submit →"

---

### Step 5: Review & Consent
**Title:** "Review & Medical Disclaimer"
**Subtitle:** "Please read and acknowledge before receiving your treatment plan"

**Content:**
1. **Summary of Input** (collapsible sections):
   - Basic Info
   - Symptoms
   - Medical History
   - Lifestyle

2. **Edit Links:** Next to each section to go back

3. **Medical Disclaimer Box:**
```
⚠️ IMPORTANT MEDICAL INFORMATION

This AI provides educational guidance from traditional Islamic
medicine literature. It does NOT replace professional medical care.

You MUST:
✓ Consult a licensed doctor for proper diagnosis
✓ Work with certified Hijama practitioner for treatment
✓ Seek emergency care for severe symptoms
✓ Inform your doctor about any Hijama treatment

By proceeding, you acknowledge that:
• This is educational guidance only
• You will seek professional medical advice
• You understand the limitations of AI
```

4. **Required Checkboxes:**
   - [ ] I understand and agree to the medical disclaimer
   - [ ] I confirm the information provided is accurate
   - [ ] I understand my data will be processed by AI

5. **Optional Email:**
   - Email input: "Email me my treatment plan (optional)"

**Final CTA:**
```
[Large, prominent button]
🩺 Get My Personalized Treatment Plan

[Below button, small text]
This will take 30-60 seconds to analyze
```

---

## 🎭 Animations & Transitions

### Page Transitions
- **Step change:** Fade out current, fade in next (300ms)
- **Progress bar:** Smooth fill animation

### Input Focus
- **Border color:** Smooth transition to teal (200ms)
- **Label:** Slide up or color change

### Button Interactions
- **Hover:** Lift 2px, add shadow (150ms)
- **Click:** Scale down to 0.98, then back to 1

### Error States
- **Shake animation:** When validation fails (500ms)
- **Fade in:** Error message appears smoothly

---

## 💬 Helpful Hints & Tooltips

### Info Icons (ⓘ)
Add next to certain fields with explanations:

**Visa Status:**
```
ⓘ Why we ask: Recent immigration status changes (especially Green Card)
are a significant factor in stress-related conditions according to
Islamic medicine research.
```

**Severity Slider:**
```
ⓘ Severity guide:
1-3: Mild discomfort, doesn't interfere with daily life
4-6: Moderate, some interference with activities
7-9: Severe, significantly impacts daily functioning
10: Unbearable, emergency care may be needed
```

**Family History:**
```
ⓘ Why this matters: Many conditions have hereditary patterns that help
inform treatment approaches in traditional medicine.
```

---

## 📊 Data Output Format

When form is submitted, structure data as JSON for the AI:

```json
{
  "patient_profile": {
    "age": 42,
    "gender": "Female",
    "severity": 8
  },
  "symptoms": {
    "description": "Severe headaches at temples and forehead",
    "duration": "3-6months",
    "timing": ["morning", "during_stress"],
    "location": "temples, forehead"
  },
  "medical_history": {
    "previous_treatments": "Over-the-counter pain relievers, tried massage",
    "current_medications": "None",
    "conditions": "None",
    "family_history": "Mother had migraines"
  },
  "lifestyle": {
    "activity_level": "sedentary",
    "stress_level": 7,
    "sleep_quality": "fair"
  },
  "consent": {
    "disclaimer_acknowledged": true,
    "data_processing_acknowledged": true,
    "email": "user@example.com"
  },
  "timestamp": "2025-01-15T10:30:00Z"
}
```

---

## ✅ Accessibility Requirements

### Keyboard Navigation
- Tab through all inputs in logical order
- Enter key submits current step
- Escape key closes modals/tooltips

### Screen Reader Support
- Proper ARIA labels on all inputs
- Announce step changes
- Announce errors clearly

### Color Contrast
- All text: Minimum 4.5:1 contrast ratio
- Buttons: Minimum 3:1 contrast
- Focus indicators: Visible on all interactive elements

### Touch Targets (Mobile)
- Minimum 44x44px
- Adequate spacing between clickable elements

---

## 🚀 Final Polish

### Welcome Message (Before Step 1)
```
┌─────────────────────────────────────────────┐
│                                             │
│         🌙 Welcome to HijamaGPT            │
│                                             │
│     السلام عليكم ورحمة الله وبركاته        │
│     (Peace and blessings be upon you)       │
│                                             │
│   Get your personalized Hijama treatment   │
│   plan in just 5 simple steps (3-5 mins)   │
│                                             │
│   ✓ Based on authentic Islamic medicine    │
│   ✓ Week-by-week treatment protocols       │
│   ✓ Completely free and private            │
│                                             │
│   [Start Your Consultation →]              │
│                                             │
│   ⚠️ For emergencies, call 911/999         │
│                                             │
└─────────────────────────────────────────────┘
```

### Thank You Message (After Submission)
```
┌─────────────────────────────────────────────┐
│                                             │
│         ✓ Information Received              │
│                                             │
│   Analyzing your symptoms using Islamic     │
│   medicine literature...                    │
│                                             │
│   [Animated loading spinner]                │
│                                             │
│   This usually takes 30-60 seconds          │
│                                             │
│   الصبر مفتاح الفرج                         │
│   (Patience is the key to relief)           │
│                                             │
└─────────────────────────────────────────────┘
```

---

## 🎯 Success Criteria

Your custom input interface should:

✅ Collect all necessary patient information
✅ Feel professional and trustworthy (medical quality)
✅ Incorporate Islamic aesthetic respectfully
✅ Be easy to complete (5 minutes or less)
✅ Work flawlessly on mobile devices
✅ Validate inputs appropriately
✅ Have clear, helpful error messages
✅ Include proper medical disclaimers
✅ Feel warm and welcoming, not clinical/cold
✅ Maintain user privacy (no data stored unless consented)

---

## 📝 Final Notes

### What Makes This Interface Special:

1. **Islamic Aesthetic:** Subtle patterns, Arabic text, respectful design
2. **Medical Credibility:** Professional, trustworthy, disclaimer-focused
3. **User-Friendly:** Multi-step reduces overwhelm, clear progress
4. **Smart Conditionals:** Shows/hides fields based on previous answers
5. **Mobile-First:** Designed for thumbs and small screens
6. **Compassionate:** Warm language, encouraging, not intimidating

### Technical Constraints (MindStudio):
- Single React component (App.tsx)
- Limited external libraries
- Must work in MindStudio's iframe
- Data passed directly to AI agent

---

## 🚀 Ready to Build!

**Copy this prompt and provide to your MindStudio custom interface builder:**

```
Create a beautiful, multi-step patient intake form for HijamaGPT following
all specifications above. Use React with TypeScript, styled with CSS-in-JS
or inline styles. Include all 5 steps with proper validation, Islamic
aesthetic elements, and smooth animations. Make it mobile-responsive and
accessible. Output the complete App.tsx file ready to use in MindStudio.
```

**بارك الله فيكم** (May Allah bless you)
**May this interface help many find healing through Hijama! 🌙**
