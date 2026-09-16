# Personal Visual System

English | [繁體中文](README.zh-TW.md)

A reusable visual specification for AI-generated slides, websites, diagrams, and technical documents.

**Define visual judgment once. Reuse it across the artifacts you generate with AI.**

![One visual language across an article, presentation, and relationship diagram](assets/examples/overview.png)

## Why

AI can generate a page or a presentation quickly. Getting it to feel right often means repeating the same feedback: use less color, stop boxing every paragraph, establish hierarchy with spacing, and show relationships clearly.

A prompt such as “clean and minimal” leaves those choices open every time. Personal Visual System records them as reusable context: a palette, type and spacing rules, visual patterns, and guidance for choosing a structure that fits the content.

## One visual language, different composition

**The goal is consistency of visual language, not consistency of layout.** These examples use fictional pipeline content so you can compare the same visual rules across media.

### Article

Natural reading flow, responsive type, a restrained callout, and an aligned comparison. Most content sits directly on the page.

![Article reference showing prose, a callout, parallel comparison, and a small process figure](assets/examples/article.png)

[Read the HTML source](examples/article.html).

### Presentation

Five fixed 16:9 slides give framing, process, comparison, evidence, and conclusion their own compositions. Stronger focal points replace the article's reading density.

![Five complete slides showing distinct title, process, comparison, evidence, and conclusion compositions](assets/examples/presentation.png)

[Read the HTML source](examples/presentation.html). Metric values are explicitly fictional.

### Diagram

Position, grouping, and connections express sequence, a decision branch, and a correction loop. Blue distinguishes the human review path.

![Diagram with Source, Normalize, Validate, Publish, and a separate Review path returning corrected batches to Normalize](assets/examples/diagram.png)

[Read the HTML source](examples/diagram.html). Open downloaded HTML locally to interact with the examples; GitHub shows their source. The overview uses an article excerpt and complete slide/diagram renders.

## What is being reused?

- **Tokens:** exact color values, with typography, spacing, and border rules in the guide. v0.1 exports the color palette as JSON and CSS.
- **Visual patterns:** callouts, flows, comparisons, metrics, tables, figures, and selective grouping.
- **Composition grammar:** rules for matching structure to meaning. A sequence becomes a flow; a comparison uses aligned regions; evidence gives the figure room; prose keeps its reading rhythm.

The [visual style guide](visual-style-guide.md) is the source of truth. It defines how to make these choices, beyond selecting colors or filling a slide template.

## Use it with AI

Attach the complete [`visual-style-guide.md`](visual-style-guide.md) to your AI conversation, then provide your actual content and desired medium. Copy this prompt:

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

For repository-aware agents such as Codex or Claude Code:

1. Give the agent access to this repository and your task-specific content.
2. Ask it to read [`AGENTS.md`](AGENTS.md) and the full guide, then inspect the relevant example.
3. Have it generate the artifact and perform visual QA for the medium.
4. Review the result. When the same preference recurs, refine the specification.

To use the CSS directly, load `tokens/tokens.css`, `styles/base.css`, then `styles/patterns.css`. Keep the relative font paths intact. The [standalone preview](style-preview.html) can also be opened offline as one file. Lato Regular and Bold are included with their font license; CJK uses the documented system fallback unless you supply a font.

## What's inside

```text
visual-style-guide.md   Canonical visual specification and color source
AGENTS.md               Instructions for repository-aware agents
style-preview.html      Self-contained visual vocabulary
README.zh-TW.md         Traditional Chinese project introduction
tokens/                 Generated JSON and CSS palette
styles/                 Minimal base styles and visual patterns
examples/               Article, five-slide presentation, and diagram
assets/examples/        Actual browser renders used in this README
assets/fonts/           Lato Regular/Bold and their existing font license
tools/                  Standard-library token generation and validation
```

After changing the palette, run from the repository root:

```sh
python3 tools/generate_tokens.py
python3 tools/validate.py
```

The generator updates the JSON, CSS, and the standalone preview's palette. Edit the guide, not generated values. Validation checks token consistency, basic HTML structure, local links, stylesheets, fonts, and required images. Render and review affected examples separately, then refresh their screenshots. Screenshots are static assets; validation does not check whether they are visually current.

## Principles

- **Spec first.** Preserve visual judgment before building components.
- **Semantics before layout.** Structure follows content relationships.
- **Reuse rules, not screenshots.** Examples demonstrate decisions; they are not content templates.
- **Usage before framework.** Add abstractions when repeated real work warrants them.

## Status and boundaries

**v0.1** includes one English specification, generated color tokens, minimal reference CSS, an offline preview, and three visually reviewed examples with rendered evidence. Traditional Chinese typography guidance remains in the English specification; this README also has a Traditional Chinese counterpart.

This version provides no component library, frontend package, automatic artifact generator, universal layout engine, or dark theme. It requires no frontend build step. Use the specification with your own tools, content, and visual review.
