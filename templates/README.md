# HTML presentation template

[Live preview](https://tsungyentsai.github.io/personal-visual-system/templates/presentation.html) · [HTML source](presentation.html) · [Visual specification](../visual-style-guide.md)

Copy `presentation.html` to start a new deck. It is a standalone HTML file with embedded Lato Regular/Bold, inline CSS, diagrams, and a small slide viewer. No installation or build step is required. The font's original SIL OFL 1.1 text is embedded in `#font-license`; CJK characters use the documented system font fallback.

The template preserves a 1600 × 900 canvas and a set of layouts developed through actual use. All slide text, diagrams, notes, questions, and source fields are editing prompts. They are not research, measured results, or personal experience. The five-slide [presentation example](../examples/presentation.html) remains a compact demonstration; this file is the reusable starting point.

## Make a deck

1. Read the visual specification and provide the actual audience, purpose, content, and constraints.
2. Choose only the layouts that express the content's relationships. Delete unused slides; the 14 main slides and 6 appendix slides are a catalog, not a required narrative or page count.
3. Edit visible text and SVGs inside `#frame > section.slide`. Keep each slide's unique `id`, one `[data-role="title"]`, and one `[data-role="page"]`. Keep main slides before appendix slides and set `data-group="main"` or `data-group="appendix"`.
4. Edit the JSON in `#deck-data`. Each `slides` entry has a `slideId` matching its HTML section. When duplicating a slide, give it a new ID and duplicate its notes entry; when deleting a slide, delete its notes entry too. Notes follow IDs when slides move. Titles, groups, labels, and page counts come from HTML automatically.
5. Replace `meta.title`, visible cover/footer placeholders, notes, timing budgets (`seconds`), transitions, cues, supporting details, Q&A, and evidence boundaries. Review these hidden fields before sharing. Empty arrays are valid for `expand`, `qa`, and `refs`.
6. Add genuine sources to `references`; cite their IDs in a slide's `refs` array or as `[S1]` in notes. Do not invent sources or numbers to fill a layout. A source entry uses `id`, `title`, `date`, `url`, `kind`, `observation`, `supports`, and `limit`; use a public HTTPS URL and a unique ID such as `S1`.
7. Open the copy in a browser. Inspect every slide, its notes, and the printed output. Rewrite or split content that does not fit; do not silently shrink type. CJK wrapping can differ across machines.

Keep CSS, viewer code, embedded fonts, and the font license with the copied HTML. The guide remains authoritative; this template is not a separate specification. Its inline palette is checked by the repository validator but is not rewritten by the token generator.

## Layout catalog

| Main slide | `data-layout` | Relationship |
| --- | --- | --- |
| 01 | `opening` | Topic, central question, discussion path |
| 02 | `comparison` | Two alternatives under shared criteria |
| 03 | `sequence` | Concrete situation followed by processing steps |
| 04 | `three-options` | Three methods toward the same goal |
| 05 | `criteria` | Partial completion versus conditions for use |
| 06 | `feedback-loop` | Four stages with explicit feedback |
| 07 | `system-map` | Boundary, subsystems, and dependencies |
| 08 | `scope` | Local efficiency versus overall outcome |
| 09 | `bottleneck` | Candidate constraints on the same system map |
| 10 | `mapping` | Process → work → planning requirements |
| 11 | `responses` | Different responses to an observed constraint |
| 12 | `two-decisions` | Two independent decision dimensions |
| 13 | `next-step` | Observe, validate, and choose a bounded next step |
| 14 | `conclusion` | Three conclusions returning to the opening question |

The six appendix layouts are `evidence`, `metric`, `readiness`, `evidence-comparison`, `checklist`, and `qa`. Keep an appendix only when it helps answer a likely question.

## Present and print

- **← / →, Space, Home / End:** navigate within the current group.
- **G / A:** open main / appendix overview. In the appendix, **Esc** returns to the previous main slide.
- **N / I / ?:** notes, sources, and help. **Esc** closes the open panel.
- **F:** fullscreen. **T:** start/pause the rehearsal timer; double-click the timer to reset it.
- **Copy notes:** copy the main narrative or all notes, including appendix and sources. Hidden notes are still part of the shared HTML.
- **Print:** use the help panel to print main slides or main plus appendix. Browser PDF output uses a 16:9 page; enable background graphics if the browser requires it.
- **Links:** `#3` opens main slide 3; `#a2` opens appendix slide 2. These positions change when slides are reordered.

On narrow screens the fixed canvas scales down; use fullscreen/landscape or notes for reading. The slides intentionally do not reflow like an article.

## Prompt for future use

```text
請先完整閱讀 visual-style-guide.md 與 templates/README.md，
再複製 templates/presentation.html 製作這次簡報。

依內容的語意關係挑選版型，不必保留所有頁面或原本順序。
保留播放、講稿、附錄、來源與列印功能。
替換所有提示文字、圖形、metadata 與隱藏講稿，不沿用示範主張。
只有我提供或可查核的數據才能使用；缺少資料時明確標示。

完成後逐頁渲染，檢查換行、溢出、圖文重疊、連線、來源、
字型替代、主講與附錄導覽，以及列印結果。

這次的讀者、目的、時間與內容：
[填入這次任務]
```
