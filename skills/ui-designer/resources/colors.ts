/**
 * HG Insights Brand Colors
 *
 * Centralized color constants for the HG Insights brand.
 * These colors are based on the official HG Insights brand guidelines.
 *
 * @see hg-brand-guidelines.md for detailed usage guidelines
 */

export const HGColors = {
  // Primary Colors
  primary: '#0046A0',           // Main brand blue - use for primary navigation, CTAs, brand elements
  primaryLight: '#0058A3',      // Slightly lighter variant - current navigation background
  secondary: '#097CCF',         // Lighter, vibrant blue - hover states, links, secondary actions

  // Accent Colors
  accent: '#FF3D6A',            // Primary accent pink/red - active states, highlights, important CTAs

  // Background & Neutral Colors
  lightBackground: '#E2ECF7',   // Soft light blue - section backgrounds, subtle highlights
  textDark: '#1B1B1B',          // Primary text for light backgrounds
  textGray: '#7D7D7D',          // Secondary text, labels, disabled states

  // UI Element Colors (derived from brand colors)
  hover: '#097CCF',             // Hover state color
  hoverAlpha: 'rgba(9, 124, 207, 0.8)', // Hover with transparency
  border: 'rgba(255, 255, 255, 0.1)',   // Subtle borders on dark backgrounds
  shadow: 'rgba(0, 0, 0, 0.1)', // Subtle shadows
} as const

/**
 * Color usage for specific components
 */
export const ComponentColors = {
  // Navigation (release=jan)
  navigation: {
    background: HGColors.primaryLight,
    text: '#FFFFFF',
    textMuted: '#D1D5DB',       // gray-300 for icons
    hover: HGColors.hoverAlpha,
    active: 'rgba(255, 255, 255, 0.1)',
    border: HGColors.border,
  },

  // Use Case Cards (release=jan)
  useCase: {
    icon: HGColors.secondary,
    iconHover: HGColors.primary,
    border: HGColors.secondary,
    comingSoonBadge: {
      bg: 'rgba(255, 61, 106, 0.1)',
      text: HGColors.accent,
      border: HGColors.accent,
    },
  },
} as const

/**
 * Tailwind-compatible color classes
 * Use these in className strings when you can't use inline styles
 */
export const TailwindColors = {
  primary: '[#0046A0]',
  primaryLight: '[#0058A3]',
  secondary: '[#097CCF]',
  accent: '[#FF3D6A]',
  lightBackground: '[#E2ECF7]',
} as const

export type HGColorKey = keyof typeof HGColors
export type ComponentColorKey = keyof typeof ComponentColors
