# Personal Visual System

English | [繁體中文](README.zh-TW.md)

A reusable visual specification for AI-generated slides, websites, diagrams, and technical documents.

**Define visual judgment once. Reuse it across different artifacts.**

## Why

AI can generate a page or presentation quickly. Getting it to feel right often means repeating the same feedback: use less color, stop boxing every paragraph, create hierarchy with spacing, and show relationships clearly.

Personal Visual System turns those recurring judgments into reusable context. It is useful if you regularly ask AI to create visual artifacts and find yourself giving the same visual feedback across different tasks.

## One visual language, different composition

**Consistency of visual language does not require consistency of layout.** These examples use fictional scenarios and neutral editing prompts to show how the same rules adapt across media. Each preview highlights one composition; the HTML contains the full example.

### Article

![Article excerpt with a clear title, natural reading flow, and a restrained callout](assets/examples/article.png)

Reading flow, clear hierarchy, and a single unboxed callout.

[Live example](https://tsungyentsai.github.io/personal-visual-system/examples/article.html) · [View source](examples/article.html)

### Presentation

![A single 16:9 template slide connecting Observe, Adjust, Check, and Use in a feedback loop](assets/examples/presentation.png)

Feedback becomes a four-stage loop. The reusable 16:9 deck includes speaker notes and an appendix.

[Live example](https://tsungyentsai.github.io/personal-visual-system/examples/presentation.html) · [View source](templates/presentation.html)

### Diagram

![Validation diagram with a primary publication path and a separate correction loop](assets/examples/diagram.png)

Grouping, position, and connections distinguish publication from review and correction.

[Live example](https://tsungyentsai.github.io/personal-visual-system/examples/diagram.html) · [View source](examples/diagram.html)

## What is being reused?

- **Tokens:** exact colors, including status and chart series, plus typography, spacing, radius, and layout values, exported as JSON and CSS custom properties.
- **Visual patterns:** flows, comparisons, metrics, tables, figures, and callouts.
- **Components:** labels, navigation, dated indexes, timelines, disclosures, related links, quotes, and code, distilled from real reading and personal-site use.
- **Composition grammar:** rules for choosing structure from meaning. Align comparisons, connect sequences, give evidence room, and keep prose in a natural reading flow.

The [visual style guide](visual-style-guide.md) is the source of truth. Start with the specification and the content's relationships; reuse its rules without copying a screenshot's layout. A palette or CSS theme alone cannot make those decisions.

## Use it with AI

Attach the complete [`visual-style-guide.md`](visual-style-guide.md), provide your content and desired medium, and copy this prompt:

```text
Read visual-style-guide.md completely and use it as the visual specification
for this task.

Preserve the content, claims, uncertainty, and semantics I provide.
Do not copy demo content or assume an example's layout is mandatory.

Reuse the palette, typography, hierarchy, spacing, visual patterns,
composition grammar, and medium-specific rules. Choose the structure from
the relationships in my content.

Before delivery, render and review the result. Check overflow, clipping,
contrast, alignment, image proportions, information hierarchy, and excessive
card usage. Check narrow screens for web output and every slide for decks.
Disclose font fallback and any deliberate departures from the specification.

My task and content:
[Describe the medium, audience, constraints, and source content here.]
```

For design agents that accept a DESIGN.md file, such as Claude Design or Google Stitch, upload `visual-style-guide.md` as is; sections 1–9 follow the DESIGN.md order.

For repository-aware agents such as Codex or Claude Code:

1. Provide repository access and the task-specific content.
2. Read [`AGENTS.md`](AGENTS.md), the full guide, and only the relevant example.
3. Generate the artifact, then render and review it visually.
4. Update the specification when the same preference repeatedly appears.

For a reusable HTML deck, copy [`templates/presentation.html`](templates/presentation.html) and follow the [template guide](templates/README.md) ([live preview](https://tsungyentsai.github.io/personal-visual-system/templates/presentation.html)). It includes editable layouts, speaker notes, an appendix, navigation, and print modes; all content is neutral editing guidance.

For direct CSS use, load `tokens/tokens.css`, `styles/base.css`, then `styles/patterns.css`. Keep relative font paths intact. The [live visual reference](https://tsungyentsai.github.io/personal-visual-system/style-preview.html) also opens offline as a [single file](style-preview.html).

## What's inside

- `visual-style-guide.md` — canonical specification and color source
- `AGENTS.md` — agent workflow
- `tokens/` — generated JSON and CSS tokens
- `styles/` — minimal reference CSS
- `examples/` — article and diagram implementations, plus the presentation entry point
- `templates/` — reusable HTML presentation and editing guide
- `assets/examples/` — three README previews
- `tools/` — token generation and validation

Refresh generated tokens and validate repository consistency:

```sh
python3 tools/generate_tokens.py
python3 tools/validate.py
```

## Status

**v0.1 release candidate.** A specification, minimal reference styles, and cross-medium examples. Add abstractions when repeated real use warrants them.

There is no component library, frontend package, automatic artifact generator, universal layout engine, or dark theme. No frontend build step is required. Screenshots are maintained manually; CJK fonts use the guide's fallback unless supplied separately.

Original project code, documentation, and assets use the [MIT License](LICENSE). Bundled and embedded Lato fonts retain the [SIL Open Font License 1.1](assets/fonts/OFL.txt).
