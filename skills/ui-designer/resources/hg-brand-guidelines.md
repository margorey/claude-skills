# HG Insights Brand Guidelines

This document outlines the brand guidelines for HG Insights based on their official website (hginsights.com). Use these guidelines for all `release=jan` UI elements to maintain brand consistency.

## Color Palette

### Primary Colors
- **Primary Blue**: `#0046A0`
  - Main brand color
  - Use for primary navigation backgrounds, CTAs, and brand elements
  - Current navigation uses `#0058A3` (slightly lighter variant)

- **Secondary Blue**: `#097CCF`
  - Lighter, more vibrant blue
  - Use for hover states, links, and secondary actions
  - Good for interactive elements that need high visibility

### Accent Colors
- **Accent Pink/Red**: `#FF3D6A`
  - Primary accent color
  - Use for active states, highlights, and important CTAs
  - Creates strong contrast against blue backgrounds
  - Excellent for selected/active navigation items

### Background & Neutral Colors
- **Background Light Blue**: `#E2ECF7`
  - Soft, light blue for backgrounds
  - Use for section backgrounds or subtle highlights
  - Can be used for secondary text on dark backgrounds

- **Text Gray (Dark)**: `#1B1B1B`
  - Primary text color for light backgrounds
  - High contrast for readability

- **Neutral Gray**: `#7D7D7D`
  - Secondary text, labels, or disabled states
  - Use sparingly on dark backgrounds

- **Light Gray for Headers**: `#E5E7EB` or `text-gray-200`
  - Better visibility on dark blue backgrounds
  - Use for section headers, labels, and secondary navigation text

## Typography

### Fonts
- **Headings**: "Nunito Sans"
  - Weight: 700-900 (Bold to Black)
  - Sizes: 40-52px for hero headings, 24-32px for section headings
  - Style: Often ALL CAPS for emphasis

- **Body Text**: "Roboto"
  - Weight: 400 (Regular), 500 (Medium), 700 (Bold)
  - Size: 16px base
  - Line height: 1.6em for comfortable reading

### Usage in Navigation
- Navigation items: 14px, medium weight (500)
- Section headers: 12px, bold (700), uppercase, tracking-wide

## Button & Interactive Elements

### Button Styles
- **Border Radius**: 100px (fully rounded/pill-shaped) for primary buttons
  - Alternative: 8px for more standard rounded corners
- **Padding**: 12px 24px (vertical horizontal)
- **Border**: 3px solid (when outlined)
- **Hover States**:
  - Background color transitions
  - Slight scale or shadow changes

### Navigation Active States
- **Background**: `#FF3D6A` (Accent Pink)
- **Text**: White (`#FFFFFF`)
- **Border Radius**: 6-8px (medium rounded)

### Hover States
- **Background**: `#097CCF` (Secondary Blue)
- **Text**: White (`#FFFFFF`)
- **Transition**: 200-300ms ease

## Spacing & Layout

### Padding & Margins
- **Base spacing unit**: 4px (use multiples: 8px, 12px, 16px, 20px, 24px)
- **Component padding**: 20-25px
- **Element margin**: 20px between major sections
- **Navigation item spacing**: 8px vertical, 12px horizontal

### Grid & Layout
- **Navigation width**: 240px (expanded)
- **Collapsed width**: 72px
- **Content max-width**: 1200-1400px
- **Responsive breakpoints**: 768px (mobile), 1024px (tablet), 1280px (desktop)

## Design Patterns

### Cards & Containers
- White backgrounds with subtle shadows: `0 1px 3px rgba(0,0,0,0.1)`
- 8px border radius for content cards
- Consistent padding: 24px

### Navigation
- Icon + text layout for expanded state
- Icon only for collapsed state
- Section dividers with lighter blue borders
- Active states highly visible with accent color

### Gradients
- Subtle gradients in hero sections
- Light to lighter variations of brand colors
- Avoid harsh gradients

## Accessibility

### Contrast Ratios
- Primary blue (#0046A0) on white: 8.6:1 (AAA)
- Accent pink (#FF3D6A) on white: 3.8:1 (AA)
- White text on primary blue: 8.6:1 (AAA)
- Ensure all text meets WCAG AA standards (4.5:1 minimum)

### Interactive Elements
- Minimum touch target: 44x44px
- Clear focus states with visible outlines
- Hover states that don't rely solely on color

## Application to release=jan Navigation

For the January release sidebar (`SidebarJan.tsx`):

1. **Background**: `#0058A3` (HG primary blue variant) ✓
2. **Active state**: `#FF3D6A` (HG accent pink) - high visibility
3. **Hover state**: `#097CCF` (HG secondary blue) - interactive feedback
4. **Section headers**: `#E5E7EB` or `text-gray-200` - readable on dark blue
5. **Default text**: `#FFFFFF` (white) - maximum contrast
6. **Borders/dividers**: `#097CCF` at low opacity or `rgba(9, 124, 207, 0.3)`

## Notes

- The brand uses vibrant, high-energy colors
- Strong contrast is emphasized throughout
- Pink accent provides a modern, tech-forward feel
- Blues convey trust and professionalism
- Rounded corners soften the technical aesthetic
