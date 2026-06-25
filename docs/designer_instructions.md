# Wise Docs Style Brief for CSS Developer

## Overall direction

Create a **modern fintech developer-docs interface**: clean, spacious, structured, trustworthy, and slightly branded. The style should feel like documentation, but with the polish of a B2B SaaS landing page.

The page should combine:

- A clear top navigation
- A bold hero section
- Product and guide cards
- Social-proof or logo sections
- Clear calls to action
- Developer-focused visuals such as code panels or API examples

## Visual style

Use a **minimal light theme** with strong contrast, generous spacing, rounded cards, and subtle borders.

Avoid:

- Heavy shadows
- Decorative gradients
- Overly playful illustrations
- Dense wiki-like layouts
- Loud color usage

The page should feel crisp, engineered, and trustworthy.

Use mostly **white or near-white backgrounds**, with dark text and a small amount of brand accent color for buttons, links, icons, and focus states.

## Typography

Use a clean sans-serif typeface similar to:

```css
font-family: Inter, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
```

Suggested hierarchy:

```css
h1 {
  font-size: clamp(3rem, 8vw, 6rem);
  line-height: 0.95;
  font-weight: 800;
  letter-spacing: -0.05em;
  text-transform: uppercase;
}

h2 {
  font-size: clamp(2rem, 4vw, 3.5rem);
  line-height: 1;
  font-weight: 750;
  letter-spacing: -0.035em;
}

h3 {
  font-size: 1.125rem;
  line-height: 1.3;
  font-weight: 700;
}

p {
  font-size: 1rem;
  line-height: 1.6;
  color: #4a5560;
}
```

The hero headline should be **large, uppercase, dense, and confident**. Body text should be very readable and restrained.

## Color palette

Use a palette close to this:

```css
:root {
  --color-bg: #ffffff;
  --color-surface: #f6f8f5;
  --color-surface-raised: #ffffff;
  --color-text: #0e1f17;
  --color-muted: #52605a;
  --color-border: #dfe6df;

  --color-brand: #9fe870;
  --color-brand-dark: #163300;
  --color-link: #163300;

  --radius-lg: 24px;
  --radius-md: 16px;
  --radius-sm: 10px;
}
```

The brand green should be used sparingly:

- Primary buttons
- Icons
- Active states
- Focus states
- Small accents

Most of the page should remain neutral and spacious.

## Layout

Use a centered max-width container:

```css
.container {
  width: min(100% - 32px, 1180px);
  margin-inline: auto;
}
```

Spacing should be generous:

```css
.section {
  padding-block: clamp(64px, 10vw, 120px);
}
```

Use responsive grids for cards:

```css
.card-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
  gap: 20px;
}
```

The page should feel modular. Each section should have:

1. A clear heading
2. Short supporting copy
3. Cards, links, examples, or calls to action

## Navigation

The header should feel like documentation navigation, not a consumer marketing navbar.

```css
.header {
  height: 72px;
  display: flex;
  align-items: center;
  border-bottom: 1px solid var(--color-border);
  background: rgba(255, 255, 255, 0.88);
  backdrop-filter: blur(12px);
  position: sticky;
  top: 0;
  z-index: 20;
}
```

Navigation links should be simple, dark, medium-weight, and understated:

```css
.nav-link {
  font-size: 0.95rem;
  font-weight: 600;
  color: var(--color-text);
  text-decoration: none;
}
```

Search should look like a docs search control, ideally with a shortcut hint:

```css
.search-button {
  border: 1px solid var(--color-border);
  border-radius: 999px;
  background: var(--color-surface);
  padding: 10px 14px;
  color: var(--color-muted);
  font-size: 0.9rem;
}
```

## Hero section

The hero should be bold and simple.

Recommended structure:

- Huge headline
- Short supporting explanation
- Primary CTA
- Secondary CTA or docs link
- Code/product visual beside or below the text

```css
.hero {
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(360px, 0.9fr);
  gap: clamp(40px, 6vw, 80px);
  align-items: center;
  padding-block: clamp(72px, 12vw, 150px);
}
```

Primary button:

```css
.button-primary {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 48px;
  padding-inline: 22px;
  border-radius: 999px;
  background: var(--color-brand);
  color: var(--color-brand-dark);
  font-weight: 700;
  text-decoration: none;
  border: none;
}
```

Secondary button:

```css
.button-secondary {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 48px;
  padding-inline: 22px;
  border-radius: 999px;
  background: transparent;
  color: var(--color-text);
  font-weight: 700;
  text-decoration: none;
  border: 1px solid var(--color-border);
}
```

## Cards

Cards should be rounded, clean, and clickable. Use borders more than shadows.

```css
.card {
  background: var(--color-surface-raised);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-lg);
  padding: 24px;
  transition: transform 160ms ease, border-color 160ms ease, box-shadow 160ms ease;
}

.card:hover {
  transform: translateY(-2px);
  border-color: #cbd8cb;
  box-shadow: 0 12px 32px rgba(14, 31, 23, 0.08);
}
```

Card content should be concise:

```css
.card-title {
  font-size: 1.125rem;
  line-height: 1.3;
  font-weight: 700;
  color: var(--color-text);
}

.card-description {
  margin-top: 8px;
  font-size: 0.95rem;
  line-height: 1.55;
  color: var(--color-muted);
}
```

Cards should work well for:

- Product categories
- API sections
- Getting-started guides
- Use cases
- Integration steps

Each card should have a clear label, short description, and subtle arrow/icon affordance.

## Code block / developer visual

Use a dark code-panel visual to reinforce the developer-documentation feel:

```css
.code-panel {
  background: #102015;
  color: #d9f7cf;
  border-radius: 28px;
  padding: 24px;
  font-family: "SFMono-Regular", Consolas, "Liberation Mono", monospace;
  font-size: 0.875rem;
  line-height: 1.7;
  box-shadow: 0 24px 70px rgba(14, 31, 23, 0.18);
}
```

Keep syntax colors subtle:

```css
.code-keyword {
  color: #9fe870;
}

.code-string {
  color: #d9f7cf;
}

.code-muted {
  color: #8da39a;
}
```

Avoid neon cyberpunk styling. The code panel should feel sophisticated and readable.

## Links

Links should feel confident but understated:

```css
a {
  color: var(--color-link);
  font-weight: 650;
  text-decoration-thickness: 1.5px;
  text-underline-offset: 3px;
}

a:hover {
  text-decoration-color: var(--color-brand);
}
```

For card links or navigation links, remove underlines and use hover states instead.

## Motion and interactions

Use small, fast transitions only:

```css
a,
button,
.card {
  transition-duration: 160ms;
  transition-timing-function: ease;
}
```

Hover states should feel polished but calm:

- Slight lift
- Border color change
- Soft shadow
- Background tint
- Icon movement of 2–4px

Avoid dramatic animations, parallax, or slow transitions.

## Icons

Use simple line icons or minimal filled icons.

Icon style:

- Rounded strokes
- Consistent size
- Dark neutral or brand green
- No complex illustrations unless used very sparingly

Example:

```css
.icon {
  width: 24px;
  height: 24px;
  color: var(--color-brand-dark);
}
```

## Logo / social-proof section

If including customer logos or partner names, keep the section understated.

```css
.logo-strip {
  display: flex;
  flex-wrap: wrap;
  gap: 32px;
  align-items: center;
  opacity: 0.75;
}
```

The goal is to communicate trust without making the page feel sales-heavy.

## Responsive behavior

On smaller screens:

- Stack the hero content
- Collapse the navigation into a menu
- Let cards become one column
- Keep generous spacing, but reduce hero headline size
- Avoid horizontal scrolling

```css
@media (max-width: 768px) {
  .hero {
    grid-template-columns: 1fr;
    padding-block: 64px;
  }

  h1 {
    font-size: clamp(3rem, 18vw, 4.5rem);
  }

  .card {
    padding: 20px;
  }
}
```

## Accessibility

Maintain strong accessibility standards:

```css
:focus-visible {
  outline: 3px solid var(--color-brand);
  outline-offset: 3px;
}
```

Ensure:

- High text contrast
- Clear focus states
- Click targets at least 44px tall
- Buttons and cards are keyboard accessible
- Search input is properly labeled
- Icons are decorative unless they convey meaning

## Content tone reflected in UI

The UI should support a tone that is:

- **Technical** — docs navigation, API reference, code examples
- **Trustworthy** — clean spacing, muted colors, minimal effects
- **Enterprise** — social proof, partner language, polished cards
- **Efficient** — quick scanning, clear CTAs, no visual clutter

## Implementation summary

Build a clean, spacious fintech documentation landing page with:

- A large uppercase hero
- Subtle green brand accents
- Rounded card grids
- Sticky docs-style navigation
- Restrained borders
- Minimal shadows
- Calm hover states
- Dark developer code panels
- Strong typographic hierarchy
- Clear, practical CTAs

## One-line brief

**Build a clean, spacious fintech documentation landing page with a large uppercase hero, subtle green brand accents, rounded card grids, sticky docs-style navigation, restrained borders, and polished but minimal interaction states.**
