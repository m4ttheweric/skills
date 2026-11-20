---
name: matt:docs-site
description: Use when building or restructuring a documentation site for a tool, CLI, file format or spec ("we need real docs", "an API reference", "a docs site so people can learn the ins and outs"), or when a README has outgrown being the only documentation.
---

# Docs site

A docs site a reader can learn from has two halves that other tools already worked out: a structure borrowed from sites of the same shape, and pages that each follow one fixed layout. Its accuracy holds only when the site is generated or tested against the source it describes.

## 1. Borrow the structure from three or four model sites

Before listing a single page, pick three or four docs sites for tools of the same shape as yours (a rule format plus a CLI: Vale, ESLint, ast-grep, Semgrep; a web framework: other frameworks; a library: libraries of the same kind). Read each one's navigation and two or three pages.

Write a **Models** section in the design: one bullet per site naming the specific patterns you take ("one reference page per config key with the same table each time", "the full `--help` output at the top of the CLI reference", "a Required and Optional table first") and one line on what you avoid. The site's structure comes from that list, not from first principles.

The usual result:

- **Navbar:** Guide (to learn), Reference (to look up), and Specification when there is a normative spec.
- **Guide:** What it is, Quick start, Core concepts (one page), Topics (one page per concept, simplest first), How-to guides (one task each), Examples (complete sample files).
- **Reference:** one page per element, config key group or command; a hub page per area; shared options defined once.
- **Specification:** generated from the spec file, one page per top-level section.

Size the page list to what a reader needs to learn the tool, usually 30 to 50 pages. A page that would only restate another page's table is a section of that page instead.

## 2. Give every page type one layout

Write the layouts into the design before writing pages, and follow them on every page of that type.

| Page type | Layout, in order |
|---|---|
| Reference: element or config | A Required and Optional table (name links to its section, type, one-line description). Then one heading per key in code font, each with a list (Type, Required, Default), a definition of one to three sentences, and a minimal example. For a key that selects or matches something: a "Selects" and a "Does not select" pair. Ends with links to the spec sections that define it. |
| Reference: CLI command | One-line purpose, usage, options grouped by task. Each option is a code-font heading with one sentence, a list (Argument, Repeatable, Default), caveats, and an example command. A shared option is one line linking to the shared options page. Then output in text and JSON from a real run, then exit codes. |
| Reference: CLI hub | Install and requirements, a table of commands (each links to its page, one-line purpose), the full `--help` output. |
| Core concepts | One or two paragraphs per term, no code, each ending with a link to its topic page. |
| Topic | Plain definition, a minimal complete example, a realistic example, edge cases under their own headings, any lookup or precedence order last as a numbered list. Explains and links; never repeats the key-by-key reference. |
| How-to | One goal, numbered steps, each step one action with its command or file. |
| Examples | One small made-up project shown whole, one sentence per file on what it shows, and a table of changes or inputs with what the tool does for each, every row from a real run. |
| Every guide page | Ends with "Next steps": two to four links, one sentence each. |

Reference pages describe the tool and link to the spec for normative detail (error order, edge-case semantics). They never paste spec text.

## 3. Write in one voice

- Guides speak to the reader as "you"; reference pages use the third person.
- Sentences of 10 to 25 words; paragraphs of one to three sentences.
- An example follows the sentence that introduces it, and is followed by one sentence on what it shows.
- Callouts are rare. A version gate reads "Requires <tool> X.Y.Z or later."
- The page never describes itself or how it was made ("every output on this page came from a real run" stays out). Say the fact, or cut it.

After drafting each page, run `python3 scripts/long-sentences.py <page.md>` from this skill's folder. Split every sentence it lists into two, until it reports none.

## 4. Take every claim from the source

- Every output sample comes from running the tool in a scratch directory, and is pasted unedited.
- Every behavior claim is checked in the source code or the spec before it is written. A claim you have not confirmed stays out.
- An output that holds a fenced block is wrapped in a longer fence, so the page's block does not close early.

## 5. Make drift fail the build

Decide in the design what is generated and what is tested:

- **Generate** anything with a single source of truth: the spec split into pages, an error-code registry, schema pages. Generated pages are written before each build and never committed.
- **Test** the hand-written reference against the source, in the repo's own test suite:
  - every command and flag the CLI's help text names has a section on its page;
  - every flag the argument parser knows appears in the help text;
  - every key in each config schema has a heading on its reference page;
  - every reference page names a real command or key;
  - no hand-written page opens a fence inside an open fence of the same length.
- **Prove each test catches something:** remove one documented item (a flag, a key) and watch the test fail, then restore it. A test that never failed is not evidence.
- Set the site generator to fail on broken links and anchors.

## 6. Review in groups, then look

- Build the site in groups of related pages. After each group, a fresh reviewer reads the pages against the source and the spec, looking for wrong claims. Fix what it finds before the next group.
- Look at each new page in the browser in light and dark mode before calling it done. Builds and reviews miss pages that render wrong.

## Common mistakes

| Mistake | Fix |
|---|---|
| Deriving the structure from audiences alone, ending with 70 pages | Take the structure from the Models section; merge pages that restate a table. |
| Options as one table row each | One heading per option with its list and an example command. |
| Reference pages that restate the spec | Describe and link; the spec pages are generated. |
| Links to pages that do not exist yet | Write the linked page first, or link the spec. |
| A coverage test nobody saw fail | Remove one documented item and watch it fail. |
