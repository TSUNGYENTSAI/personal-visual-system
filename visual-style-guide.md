# Visual style guide: warm white, soft green, gray blue

Specification 1.4 · 2026-12-01 · Repository release v0.1 · Slides, websites, diagrams, and technical documents

This is a content-independent visual specification. Provide the complete file to an AI without requiring a particular framework or plugin. This guide owns the rules and exact values; HTML examples demonstrate how they look.

Sections 1–9 follow the common DESIGN.md order (theme, color, typography, components, layout, depth, do's and don'ts, responsive behavior, agent guide), so design agents can read this file directly. Composition grammar, the part that chooses structure from meaning, lives in section 5 and applies to every medium.

## Quick instruction for an AI

Use a light, restrained, low-saturation visual language with clear structure. Use warm white `#FCFCFA`, neutral charcoal `#303438` for body text and headings, and neutral gray `#666A70` for secondary text. Neutrals carry structure. Deep green `#356B5B` marks focus and interaction feedback; soft green `#5F8D7A` marks connections and meaningful diagram accents; pale green `#EFF5F2` groups primary information. Gray blue `#345A78` identifies text links and, when needed, a distinct secondary category. Prefer Lato for Latin text and Noto Sans TC for Traditional Chinese; disclose system font fallback. Use thin borders, 6–8 px radii, generous whitespace, and clear type hierarchy. Establish one focal point per region. Organize through spacing and alignment before adding containers. Avoid gradients, neon, glass effects, and heavy shadows. Use a fixed 16:9 canvas for slides and responsive layouts with separate type sizes for web pages. Preserve the task's content and meaning; never import demo claims. Check fonts, overflow, contrast, and narrow screens before delivery.

## 1. Visual theme and atmosphere

| Aspect | Rule |
| --- | --- |
| Character | Quiet, clear, ordered; alignment, hierarchy, and relationships carry emphasis |
| Visual field | Predominantly warm white with neutral charcoal text; green for focus, interaction feedback, and meaningful accents; gray for supporting information; gray blue for text links and a distinct secondary category |
| Decoration | Must serve information; do not add icons, cards, color blocks, or background patterns to fill space |
| Content | Topic, sections, page count, people, and data belong to the new task |
| Stable rules | Exact palette, restrained saturation, type hierarchy, small radii, consistent color roles |
| Adaptable choices | Columns, density, category meanings, type scale, and whitespace adapt to the medium |

The baseline identity consists of the palette, Lato, a 1600 × 900 slide canvas, thin borders, and small radii. Semantic token names, CJK fallbacks, web sizing, the spacing scale, interaction rules, and contrast targets are cross-medium recommendations. This distinction preserves which values are fixed and which choices should adapt; it does not imply a universal template.

Maintain this personal specification independently. Public examples use fictional, generic content. Do not import employer branding, logos, CSS, templates, internal prompts, screenshots, proprietary names, or confidential data. Never treat demonstration text or numbers as the user's achievements. Preserve supplied facts, uncertainty, and semantic relationships.

**Atmosphere:** calm, editorial, and technical; closer to a well-set report than a product launch. **Density:** medium to low; one idea and one first-seen focus per region, with whitespace doing most of the grouping. **Voice of the visuals:** precise rather than decorative; color and lines appear where they explain a relationship.

## 2. Color palette and roles

The following block is the canonical machine-readable palette. Edit values here, then run `python3 tools/generate_tokens.py`. Keys map directly to CSS custom properties such as `--accent-text`.

<!-- style-tokens:start -->
```json
{
  "canvas": "#FCFCFA",
  "text": "#303438",
  "heading": "#303438",
  "muted": "#666A70",
  "accent-text": "#356B5B",
  "accent-line": "#5F8D7A",
  "accent-fill": "#DCE9E3",
  "accent-surface": "#EFF5F2",
  "accent-border": "#A8BFB2",
  "secondary": "#4B7191",
  "secondary-text": "#345A78",
  "secondary-fill": "#DFE8EF",
  "secondary-border": "#8DA6B9",
  "neutral-fill": "#ECEFED",
  "neutral-surface": "#F5F7F6",
  "border": "#CCD3D0",
  "on-dark": "#FFFFFF",
  "warning-text": "#7A5410",
  "warning-fill": "#F7EEDB",
  "warning-border": "#D8BE8A",
  "danger-text": "#9A3A31",
  "danger-fill": "#F8E7E4",
  "danger-border": "#D9A49C",
  "chart-1": "#2D8E6B",
  "chart-2": "#8C5087",
  "chart-3": "#B38236",
  "chart-4": "#2E669C",
  "chart-5": "#B6675A"
}
```
<!-- style-tokens:end -->

| Role | Background | Text / line | Application |
| --- | --- | --- | --- |
| Page | `canvas` | `text`, `heading`, `muted` | Warm white dominates; headings share the text color; do not lower body-text opacity |
| Text link | `canvas` or light surface | `secondary-text`; hover `accent-text` | Underlined; the only default use of gray blue outside a secondary category |
| Primary group | `accent-surface` | `text` or `accent-text`; `accent-border` | Process, key summary, or primary category |
| Core / selected item | `accent-fill` | `accent-text`; `accent-line` | One emphasis level above a normal group; add a label or selection indicator |
| Secondary category | `secondary-fill` | `secondary-text`; `secondary-border` | Only when a category distinction is needed |
| Neutral group | `neutral-surface` or `neutral-fill` | `text`, `muted`; `border` | Inputs, context, or supporting information |
| Primary web action | `accent-text` | `on-dark` | One primary action per region |
| Connections | `canvas` | `accent-line` | Relationships and single-series data; use `accent-text` for small text |
| Chart series | `canvas` | `chart-1` … `chart-5` in fixed order | Two or more series; labels stay in `text` or `muted` |
| Warning state | `warning-fill` | `warning-text`; `warning-border` | Caution that needs attention; always with a label or icon |
| Danger state | `danger-fill` | `danger-text`; `danger-border` | Failure, error, or irreversible risk; always with a label or icon |

Build hierarchy first with warm white, neutral text, and gray rules; size, weight, and spacing distinguish headings, not a lighter color. Add a green focal point, then blue only if another category requires it. Most pages need only one accent family. Keep the category mapping consistent throughout an artifact; green can mean a primary system, blue a secondary analytical path, and gray context, but these meanings depend on the task.

Green does not automatically mean success. Gray blue is the text-link color; when it also marks a category, keep links distinguishable by underline. Status colors are reserved for state: `warning-*` for caution and `danger-*` for failure or risk. Success uses the accent family and information uses the secondary family, each with an explicit label. Never reuse status colors as chart series or decoration, and never let color alone carry a state. Do not use white text on soft green or pale blue, or pale text on warm white. Low saturation belongs in fills, not illegible body text.

Use an internal contrast target of at least 4.5:1 for ordinary text against its actual background. Reserve `muted` for warm white or very light surfaces; on stronger fills use `text` or the corresponding dark category text. Pale borders group information; they must not be the only way to identify an essential control.

## 3. Typography rules

Lato Regular 400 and Bold 700 are the baseline Latin weights. Light and Italic are optional, not required. The baseline slide scale uses a 45 px title, 27–30 px body, and 20–23 px captions on a 1600 × 900 canvas; composition can vary by slide.

```css
font-family: Lato, "Noto Sans TC", "PingFang TC", "Microsoft JhengHei", Arial, sans-serif;
```

Lato covers Latin text and numbers; later fonts cover Traditional Chinese. Noto Sans TC is not bundled. For identical CJK rendering across machines, supply appropriately licensed fonts and verify that they load. The reference examples bundle the existing Lato Regular and Bold fonts with their original font license in `assets/fonts/`; the standalone preview embeds them and their license.

| Level | Slides: 1600 × 900 | Web: desktop / mobile | Weight / purpose |
| --- | --- | --- | --- |
| Page title | 45 px | 40–48 / 30–36 px | 400; main topic |
| Section heading | 30–36 px | 24–28 / 22–24 px | 700; section hierarchy |
| Component heading | 27–30 px | 18–20 px | 700; short label |
| Body | 27–30 px | 18 / 16–18 px | 400; main information |
| Caption / support | 20–23 px | 14–16 px | 400; never the sole location of essential information |
| Label / meta | 20–22 px | 12–14 px | 400 or 700; kickers, dates, and metadata only; never descriptive sentences |
| Key number | 50–80 px; up to 96 px if needed | 40–56 px | 700; include label, unit, scope, and context |

Use heading line-height around 1.2 and slide body line-height 1.35–1.45. Web prose, including CJK, can use 1.6; short labels may be tighter. Centered slide titles and wider Latin tracking are optional. Align web prose and navigation left. Do not transfer 3 px English title tracking directly to Chinese. Uppercase Latin labels may use 0.06–0.12 em tracking; Chinese labels use none. Dates and numbers in lists use tabular figures. Lato Italic is not bundled; do not rely on italic for meaning.

Bold only key terms, headings, and numbers. Do not make whole pages bold or create hierarchy by fading text. If content does not fit, rearrange it, change columns, or discuss splitting pages. Never silently delete, truncate, or shrink text below the specified scale.

## 4. Component stylings

Components are recurring small structures distilled from real use. Use one only when its meaning applies; a page does not need all of them. Values follow sections 2, 3, and 5. "Web" means websites and articles; "Slides" means the 16:9 canvas.

### Buttons, links, and focus

Use deep green with white text for primary actions; hover can use the body-text color. Secondary buttons use transparent fill, deep-green text, and a deep-green border. Inline text links use `secondary-text` with a 1 px underline and 4 px offset; on hover they turn `accent-text` with a 2 px underline. Navigation and footer links may use `muted` without an underline at rest, provided hover and focus are visible. Keyboard focus uses a 2 px deep-green outline with 3 px offset; never remove visible focus. Aim for controls at least 44 px high. Indicate selection through text, an icon, or semantic attributes as well as fill. Default to no animation; when needed, keep transitions brief and respect reduced-motion preferences.

### Text and callouts

Place ordinary prose directly on the canvas. A summary can use a 3 px green left rule, 20–24 px padding, and a deep-green heading; a fill is optional. Keep one first-seen focus per region.

### Tables

Use `neutral-surface` for table headers with dark text and an optional 2 px green top rule. Separate rows with 1 px gray rules. Align text left, values right, and keep units consistent within a column. Remove vertical gridlines and surplus fills before checking whether comparisons remain clear. Parallel prose can use aligned headings and whitespace without enclosing boxes.

### Charts and metrics

Use `accent-line` for a single series. For two to five series, assign `chart-1` to `chart-5` in that fixed order, never cycled or reordered by rank; a filtered series keeps its color. The order was validated for color-vision deficiency and normal-vision separation against `canvas`; slightly higher chroma than the interface palette keeps marks distinguishable. More than five series fold into an "Other" group in `muted` gray, or become small multiples. Show a legend for two or more series and label up to four directly; values and labels use text colors, not series colors. Use one y-axis; split different measures into separate charts. Keep gridlines pale. Preserve real data scales, units, and sources. Explicitly label fictional values and illustrative charts; they must never look like actual reported outcomes.

### Images and captions

Preserve aspect ratio. Do not stretch images or tint photographs green. Use `contain` for product screenshots and information graphics to avoid cutting off text. Crop only decorative photography when appropriate. Align figures with nearby text and put a caption or source below.

### Recurring components

| Component | Medium | Structure | Rules |
| --- | --- | --- | --- |
| Label (kicker) | Web, slides | Short uppercase Latin or plain Chinese text above a heading | `accent-text`, label/meta size; at most one per section; it names the section, it does not repeat the heading |
| Site header and navigation | Web | Name plus 3–5 links; a top bar, or a sticky left sidebar on long reading pages | Links use `muted`, no underline at rest, `accent-text` with underline on hover; at least 44 px targets; a sidebar moves to the top at 960 px |
| Footer | Web | Name and a short link row, separated by a 1 px `border` rule | Same link treatment as navigation; no second navigation tree |
| Skip link | Web | First focusable element, hidden until focused | `accent-text` fill with `on-dark` text when visible |
| Dated index | Web | List of entries: date plus title, optional language or type note | Date in `muted`, label/meta size, tabular figures; title is the link; 1 px rules between rows or open spacing, no cards; stack date above title at 640 px |
| Timeline | Web, slides | Horizontal 1 px `border` line with 11 px ring markers in `accent-line`; period, name, one-line description below each | Mark only the current or selected stage with a filled marker plus text; keep order chronological; on narrow screens use a labeled, keyboard-focusable horizontal scroll region rather than shrinking text |
| Disclosure | Web | Native `details` and `summary` revealing secondary detail inline | Summary in `muted` with a direction indicator; visible focus; the closed state must still convey the main point; deep links to hidden content should open it |
| Related links | Web | Aside beside or below prose: 2 px `accent-line` top rule, small `accent-text` heading, dated link list | Up to about five links; separate rows with 1 px rules; place after the claim they support |
| Quote and callout | Web, slides | 3 px `accent-line` left rule; optional `accent-surface` fill; 16–24 px padding | One key statement or summary; never a box per paragraph; a heading is optional |
| Code | Web | Inline code on `neutral-fill`; blocks on `neutral-surface` with 1 px `border`, 6 px radius, 16–24 px padding | Monospace stack `ui-monospace, SFMono-Regular, Consolas, monospace` at about 0.88 em; blocks scroll horizontally inside themselves; use plain text diagrams only when a drawn figure is not worth it |
| Wide table | Web | Table inside a labeled local scroll region | Keep a minimum width that preserves columns; or, for comparisons with few columns, stack each row as a labeled block at 640 px |

Two compositions from personal sites stay guidance, not fixed components. An introduction can pair a large name with a role label, one positioning sentence, a short paragraph, and a quiet link row; an optional illustration must not push the text below the fold and shrinks beside the name on narrow screens. A position statement can pair a short numbered label, a large claim, supporting prose, and a related-links aside. Recompose both for the content rather than copying a page.

## 5. Layout principles and composition grammar

| Property | Recommendation | Boundary |
| --- | --- | --- |
| Web spacing scale | 4, 8, 12, 16, 24, 32, 48, 64 px | Equal relationships use equal spacing |
| Slide safe area | 65–80 px left/right; about 45–65 px top/bottom | Reserve title and page-number areas |
| Slide column gap | 24–60 px | Adjust to relationship strength; web scale is not mandatory |
| Web content width | About 1120 px maximum; prose around 60–70 Latin characters (about 760 px) | At least 20 px side padding on mobile |
| Container padding | Web 20–24 px; slides 18–28 px | Give text room inside the boundary |
| Radius | 6–8 px | Applies to cards, figures, and code blocks alike; avoid pill-shaped content containers |

Use whitespace, alignment, and rules first. Add containers only for a meaningful boundary, a color role, or interaction. Avoid nested layers of cards.

### Machine-readable scale

The following block exports the typography, spacing, shape, and layout values above as CSS custom properties, such as `--space-4` or `--type-body`. Web values use the desktop end of each range; `-mobile` values apply at or below 640 px. Breakpoints are listed for reference; CSS media queries cannot read custom properties.

<!-- scale-tokens:start -->
```json
{
  "font-sans": "Lato, \"Noto Sans TC\", \"PingFang TC\", \"Microsoft JhengHei\", Arial, sans-serif",
  "font-mono": "ui-monospace, SFMono-Regular, Consolas, monospace",
  "type-title": "48px",
  "type-section": "28px",
  "type-component": "20px",
  "type-body": "18px",
  "type-caption": "14px",
  "type-label": "13px",
  "type-metric": "56px",
  "type-title-mobile": "34px",
  "type-section-mobile": "24px",
  "type-body-mobile": "17px",
  "slide-title": "45px",
  "slide-body": "28px",
  "slide-caption": "22px",
  "slide-label": "21px",
  "leading-heading": "1.2",
  "leading-body": "1.6",
  "leading-slide": "1.4",
  "space-1": "4px",
  "space-2": "8px",
  "space-3": "12px",
  "space-4": "16px",
  "space-5": "24px",
  "space-6": "32px",
  "space-7": "48px",
  "space-8": "64px",
  "radius-sm": "6px",
  "radius-md": "8px",
  "border-width": "1px",
  "accent-width": "2px",
  "rule-width": "3px",
  "content-max": "1120px",
  "prose-max": "760px",
  "gutter-mobile": "20px",
  "touch-target": "44px",
  "breakpoint-medium": "960px",
  "breakpoint-narrow": "640px",
  "slide-width": "1600px",
  "slide-height": "900px"
}
```
<!-- scale-tokens:end -->

### Composition grammar

Choose a structure by the relationship in the content, then apply the visual language. A pattern is a useful structure, not a mandatory template.

| Meaning | Structure | What to preserve |
| --- | --- | --- |
| Sequence | Ordered steps or a directed flow | Actual order and dependencies |
| Comparison | Parallel, aligned regions or a table | Shared criteria, units, and equivalent emphasis |
| Evidence | Figure or screenshot as the primary visual object | Legibility, aspect ratio, caption, source, and limitations |
| Metric | Number with label, unit, scope, and context | Meaning of the measurement, not just its magnitude |
| Hierarchy | Typography, spacing, and grouping | Parent–child relationships and reading order |
| Narrative prose | Natural reading flow with section breaks | Argument and continuity; no box per paragraph |
| Branch / feedback | Labeled connectors and explicit paths | Direction, conditions, and real loop semantics |

### Processes and relationship diagrams

Use `neutral-surface` for inputs, `accent-surface` for main steps, and `secondary-fill` only for a distinct category. Connectors use `accent-line`, clear direction, and endpoints at node edges. Never route an arrow through text. Prefer a short heading plus one supporting line; align parallel items. Draw branches and loops according to the true relationship, not the available layout.

**Diagrams:** position, grouping, and labeled connections carry meaning. Keep labels readable; if a diagram cannot reflow without changing its topology, provide local scrolling and an equivalent textual explanation.

## 6. Depth and elevation

The system is flat. Depth comes from surface order and thin lines, not light effects.

| Property | Recommendation | Boundary |
| --- | --- | --- |
| Normal border | 1 px, `border` or a category border | Quiet grouping, not the focal point |
| Accent / connector | About 2 px; local side accent 3–4 px | No thick frame around the entire page |
| Shadow | None by default | A slide viewer's outer shadow is not part of the slide design |

Surfaces step up in this order: `canvas`, then `neutral-surface` or `accent-surface` for a group, then `accent-fill` or `secondary-fill` for a core or selected item. Do not stack more than two surface levels; avoid gradients, glass effects, glows, and nested cards.

**Dark mode:** this version defines only a light theme. Define and verify new pairings for a dark theme; do not invert the palette automatically.

## 7. Do's and don'ts

| Situation | Prefer | Avoid |
| --- | --- | --- |
| Three peer concepts | Shared pale surfaces, alignment, and type; emphasize real differences | A different saturated color and radius for each item |
| Primary / secondary hierarchy | Type size, whitespace, and selective deep green | Every heading, border, and number made equally heavy |
| Soft colors | Light backgrounds with dark text | Pale-green text on warm white or white on soft green |
| Too much content | Recompose, grow a web region, or discuss another slide | Silent deletion, clipping, or illegible shrinking |
| Reusing the system | Color roles, type proportions, lines, and spacing | Copying demo titles, identities, projects, or outcome numbers |

## 8. Responsive behavior and media

| Property | Recommendation | Boundary |
| --- | --- | --- |
| Web breakpoints | 960 px and 640 px | At or below 960 px: sidebars move to the top and columns reduce; at or below 640 px: one column and 20 px gutters |

Interactive targets are at least 44 px high on every width. Gutters own horizontal padding; sections own vertical spacing.

**Slides:** use a fixed 1600 × 900 canvas, 16:9. Converting to 1920 × 1080 multiplies all sizes, spacing, lines, and coordinates by 1.2; this is canvas scaling, not px-to-pt conversion. A viewer may scale the whole slide proportionally. Inspect every final slide after export. Use fewer ideas and a stronger focal point than a reading page. Process, comparison, evidence, and conclusion slides should have different compositions.

**Web and articles:** reuse colors, type relationships, and patterns with web sizes. Two or three columns may become one column in reading order. Flows may turn vertical. Wide tables or diagrams may use a clearly labeled, keyboard-accessible local scroll region. Do not shrink an entire slide into a mobile article or reduce text size to hide overflow.

## 9. Agent prompt guide

Provide this entire guide with the task's content. Choose relevant examples as visual references, never as content or layout requirements. When this file is used alone, the following instructions are enough; [README.md](README.md) has a longer prompt and workflow.

```text
Use this guide as the visual specification. Preserve my content, claims,
uncertainty, and meaning; never copy demo content or an example's layout.
Choose structure from the relationships in the content (section 5), then
apply the palette, type, components, and spacing. Render the result and run
the delivery checks below; disclose font fallback and any departures.
```

### Delivery checks

- Use this file's palette; explain the function and scope of any additional color.
- Keep category meanings and hierarchy consistent. Pair necessary color semantics with text or shape.
- Verify actual font loading, CJK glyphs, and weights; disclose fallback.
- Check clipping, overlap, truncation, image proportions, and arrows crossing text.
- Measure ordinary text against its actual background using the contrast target.
- Inspect web layouts at approximately 1440, 768, and 390 px; no document-wide horizontal overflow.
- Test keyboard focus, hover, selected state, and action results wherever interactive; static elements must not pretend to be controls.
- Review every slide at the final canvas size and with final fonts. Clearly label fictional data.
- Confirm that the structure reflects the content's meaning and that containers serve a purpose.

### Maintaining the specification

- [style-preview.html](style-preview.html) is a self-contained, offline visual reference with embedded Lato and its font license. Its layout is maintained directly; the token generator synchronizes its marked palette and swatch labels.
- [tokens/tokens.json](tokens/tokens.json) and [tokens/tokens.css](tokens/tokens.css) are generated from the JSON block above. Do not edit them by hand. Colors and the scale block are machine-readable; the token generator also rewrites the presentation template's inline palette. Reference CSS keeps literal values that match the scale.
- [styles/base.css](styles/base.css) and [styles/patterns.css](styles/patterns.css) are minimal reference implementations. Fix shared behavior there, medium-specific composition in the relevant example, and design rules here.
- Run `python3 tools/generate_tokens.py`, then `python3 tools/validate.py` after changes. Refresh affected screenshots after visual review; static screenshots are not automatically rebuilt or checked for freshness.
- Screenshots are actual browser renders: a representative article excerpt, one full process slide, and a complete diagram. Preview crops do not change the underlying examples.
- English is canonical; keep the Traditional Chinese README aligned without maintaining a second specification. New visual judgments should enter this guide after repeated real use.
