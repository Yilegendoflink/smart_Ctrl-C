UI Design Guidelines for Vibe Coding
Basic Rules
Use a 8px baseline grid system for all spacing, padding, margin
Keep UI clean, minimal, modern, and accessible
Support both light & dark mode
Responsive: mobile-first, tablet, desktop
Smooth transitions: all 0.2s ease-out
No cluttered layouts, no random colors, no harsh contrasts
Color System
Light Mode
Primary: #165DFF
Secondary: #6B7280
Success: #10B981
Warning: #F59E0B
Danger: #EF4444
Background: #FFFFFF
Surface: #F9FAFB
Border: #E5E7EB
Text-primary: #111827
Text-secondary: #4B5563
Text-tertiary: #9CA3AF
Dark Mode
Primary: #3B82F6
Secondary: #9CA3AF
Success: #34D399
Warning: #FBBF24
Danger: #F87171
Background: #111827
Surface: #1F2937
Border: #374151
Text-primary: #F9FAFB
Text-secondary: #D1D5DB
Text-tertiary: #6B7280
Typography
Font family: Inter, system-ui, sans-serif
Line height: 1.5 for body, 1.2 for headings
Font weights:
Regular: 400
Medium: 500
Semibold: 600
Bold: 700
Heading scale
H1: 2rem / 32px
H2: 1.5rem / 24px
H3: 1.25rem / 20px
H4: 1.125rem / 18px
Body: 1rem / 16px
Small: 0.875rem / 14px
Caption: 0.75rem / 12px
Spacing System
1 = 4px
2 = 8px (base)
3 = 12px
4 = 16px
5 = 20px
6 = 24px
8 = 32px
10 = 40px
12 = 48px
16 = 64px
20 = 80px
Border & Radius
Radius small: 4px
Radius default: 6px
Radius large: 8px
Radius full: 9999px
Border width: 1px
Shadow light: 0 1px 2px rgba(0,0,0,0.05)
Shadow medium: 0 4px 6px rgba(0,0,0,0.1)
Components Rules
Button
Padding: 8px 16px
Radius: 6px
Font weight: 500
Hover: slight darken / lighten
Active: scale 0.98
Disabled: opacity 0.5
Input
Padding: 8px 12px
Border: 1px solid border color
Focus: primary color outline
Radius: 6px
Placeholder: tertiary text
Card
Background: surface color
Padding: 16px
Radius: 8px
Shadow: light
Gap between items: 12px
Layout
Max content width: 1200px
Container padding: 16px mobile, 24px desktop
Flex & Grid only for layout
Gap preferred over margin
Behavior
All interactive elements have hover/focus states
Scroll smooth
No jarring animations
Form validation clear and non-intrusive
Loading states must be provided
Code Style
Use semantic HTML
Prefer CSS variables for theming
Use flex/grid instead of float
Use consistent class naming
Keep components modular and reusable