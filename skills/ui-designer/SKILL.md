---
name: HG Insights Brand System
description: Apply HG Insights brand colors, typography, spacing, and design patterns when building UI components for consistent, accessible front-end experiences.
version: 1.0.0
---

## Overview

This skill provides HG Insights' official brand guidelines and design system for building consistent, professional front-end applications. Use these guidelines when creating React components, implementing layouts, or making any UI/UX decisions to ensure brand consistency across all HG products.

Claude will reference this skill when you're working on UI components, styling, color choices, typography, spacing, or any visual design decisions.

## When to Apply

Apply these guidelines when:
- Creating new React components or UI elements
- Implementing layouts, navigation, or page structures
- Choosing colors, fonts, or visual styles
- Building interactive elements (buttons, forms, cards, modals)
- Making spacing or sizing decisions
- Ensuring accessibility and responsive design
- Reviewing or refactoring existing UI code
- Writing component documentation

## HG Insights Brand Colors

### Primary Colors
- **Primary Blue**: `#0046A0` - Main brand color for primary navigation, CTAs, and brand elements
- **Primary Light**: `#0058A3` - Slightly lighter variant, currently used for navigation background
- **Secondary Blue**: `#097CCF` - Lighter, vibrant blue for hover states, links, and secondary actions

### Accent Colors
- **Accent Pink**: `#FF3D6A` - Primary accent for active states, highlights, and important CTAs
  - Creates strong contrast against blue backgrounds
  - Excellent for selected/active navigation items

### Background & Neutral Colors
- **Light Background**: `#E2ECF7` - Soft light blue for section backgrounds or subtle highlights
- **Text Dark**: `#1B1B1B` - Primary text color for light backgrounds (high contrast)
- **Text Gray**: `#7D7D7D` - Secondary text, labels, or disabled states
- **Light Gray**: `#E5E7EB` - Better visibility on dark blue backgrounds for headers and labels

### Usage Examples

```typescript
// Import centralized colors
import { HGColors, ComponentColors } from '@/branding/colors'

// Use brand colors
const primaryColor = HGColors.primary        // #0046A0
const hoverColor = HGColors.hover            // #097CCF
const accentColor = HGColors.accent          // #FF3D6A

// Use component-specific colors
const navBg = ComponentColors.navigation.background
const navText = ComponentColors.navigation.text
```

## Typography

### Font Families
- **Headings**: "Nunito Sans"
  - Weights: 700-900 (Bold to Black)
  - Sizes: 40-52px for hero headings, 24-32px for section headings
  - Style: Often ALL CAPS for emphasis

- **Body Text**: "Roboto"
  - Weight: 400 (Regular), 500 (Medium), 700 (Bold)
  - Size: 16px base
  - Line height: 1.6em for comfortable reading

### Navigation Typography
- Navigation items: 14px, medium weight (500)
- Section headers: 12px, bold (700), uppercase, tracking-wide

## Spacing System

### Base Unit: 4px
Use multiples of the 4px base unit:
- `4px`, `8px`, `12px`, `16px`, `20px`, `24px`, `32px`, `40px`, `48px`

### Component Spacing
- Component padding: 20-25px
- Element margin: 20px between major sections
- Navigation item spacing: 8px vertical, 12px horizontal
- Card padding: 24px

### Layout Guidelines
- Navigation width: 240px (expanded), 72px (collapsed)
- Content max-width: 1200-1400px
- Responsive breakpoints: 768px (mobile), 1024px (tablet), 1280px (desktop)

## Component Patterns

### Buttons
- **Border Radius**: 100px (pill-shaped) for primary buttons, or 8px for standard rounded
- **Padding**: 12px 24px (vertical horizontal)
- **Border**: 3px solid (when outlined)
- **Hover**: Background color transitions with 200-300ms ease

```jsx
// Good: Using design system
<button className="bg-[#0046A0] hover:bg-[#097CCF] text-white px-6 py-3 rounded-full">
  Submit
</button>

// Bad: Custom values
<button style={{padding: '13px 27px', backgroundColor: '#3498db'}}>
  Submit
</button>
```

### Navigation
- **Background**: `#0058A3` (HG primary blue variant)
- **Active state**: `#FF3D6A` (HG accent pink) with white text
- **Hover state**: `#097CCF` (HG secondary blue) or `rgba(9, 124, 207, 0.8)`
- **Section headers**: `#E5E7EB` for readability on dark blue
- **Borders/dividers**: `rgba(9, 124, 207, 0.3)` for subtle separation

### Cards & Containers
- White backgrounds with subtle shadows: `0 1px 3px rgba(0,0,0,0.1)`
- 8px border radius for content cards
- Consistent padding: 24px
- Use light blue (`#E2ECF7`) for secondary backgrounds

## Accessibility Standards

### Contrast Ratios (WCAG AA minimum: 4.5:1)
- Primary blue (#0046A0) on white: **8.6:1** (AAA) ✓
- Accent pink (#FF3D6A) on white: **3.8:1** (AA) ✓
- White text on primary blue: **8.6:1** (AAA) ✓
- Always verify text meets WCAG AA standards

### Interactive Elements
- Minimum touch target: **44x44px**
- Clear focus states with visible outlines
- Hover states that don't rely solely on color
- Keyboard navigation support for all interactive elements

## Design Principles

1. **Consistency First**: Always use design system values rather than custom values
2. **Brand Identity**: Use the vibrant blue and pink combination for modern, tech-forward feel
3. **High Contrast**: Emphasize strong contrast for readability and accessibility
4. **Rounded Corners**: Use rounded corners to soften the technical aesthetic
5. **Professional Trust**: Blues convey trust and professionalism

## Code Examples

### Good: Using Brand System
```jsx
import { HGColors } from '@/branding/colors'

function PrimaryButton({ children, onClick }) {
  return (
    <button
      onClick={onClick}
      className="px-6 py-3 rounded-full text-white font-medium transition-colors"
      style={{
        backgroundColor: HGColors.primary,
        ':hover': { backgroundColor: HGColors.secondary }
      }}
    >
      {children}
    </button>
  )
}
```

### Bad: Ignoring Brand System
```jsx
// Don't do this - uses random colors and spacing
function PrimaryButton({ children, onClick }) {
  return (
    <button
      onClick={onClick}
      style={{
        background: 'linear-gradient(45deg, #667eea, #764ba2)',
        padding: '13px 27px',
        fontSize: '15.5px'
      }}
    >
      {children}
    </button>
  )
}
```

## Resources

Detailed reference materials are available in the `resources/` folder:

- **hg-brand-guidelines.md** - Complete brand guidelines with detailed usage notes
- **colors.ts** - TypeScript color constants file for direct import
- **HG Insights.Logo Lockup Blue.png** - Official logo for reference

For complete brand assets including all logo variations, refer to the main branding repository.

## Notes

- The brand uses vibrant, high-energy colors for a modern feel
- Pink accent provides differentiation in the B2B tech space
- Strong contrast is emphasized throughout for accessibility
- All measurements and colors should match these exact specifications
- When in doubt, refer to the detailed guidelines in the resources folder
