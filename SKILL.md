---
name: llmwiki
description: Manage, compile, structure, and query an LLM-powered personal wiki (LLMWiki) within a workspace. Helps ingestion of raw sources, entity extraction, consolidation of duplicate concepts, automatic cross-linking, index maintenance, and semantic retrieval.
---

# LLMWiki Management Skill

This skill guides the AI agent on how to manage, compile, and query a local, Markdown-based **LLMWiki** (inspired by Andrej Karpathy's concept of persistent, agent-synthesized knowledge bases). 

Unlike standard RAG (Retrieval-Augmented Generation) which performs dynamic searches on raw, unorganized inputs, an **LLMWiki** compiles raw source materials once into a structured, highly synthesized, and interlinked knowledge base of Markdown files.

---

## 1. Directory Structure

A standard LLMWiki workspace follows this layout:

```
LLMWiki/
├── sources/               # Raw, unprocessed source inputs (PDFs, transcripts, text clippings)
├── wiki/                  # The compiled, structured Wiki (Markdown files)
│   ├── Home.md            # Wiki homepage / Entry point
│   ├── index.md           # Alphabetical index and categories
│   ├── entities/          # Profiles of people, companies, tools, repositories
│   ├── concepts/          # Deep dives on technical concepts, algorithms, frameworks
│   └── logs/              # Ingestion logs and compilation summaries
└── scripts/               # Helper utilities (compilers, checkers, search scripts)
```

---

## 2. Core Agent Workflows

When activated for LLMWiki tasks, follow these operational workflows:

### A. Ingestion & Entity Extraction
1. Look in the `sources/` folder for new or uncompiled files.
2. Read the source file. Identify key entities (people, technologies, events) and core concepts.
3. For each identified entity/concept:
   - Check if a file already exists in `wiki/entities/<Name>.md` or `wiki/concepts/<Name>.md`.
   - If not, create it using the template below.
   - If it exists, merge the new information (see **Synthesis & Merging**).

### B. Synthesis & Merging
To update an existing wiki page with new information:
* **Preserve Hand-written Edits**: Do not overwrite manual additions. Use clear block dividers if helpful.
* **De-duplicate**: Combine similar facts and resolve contradictions.
* **Timeline/History**: Maintain a chronological list of updates or logs if the entity or concept changes over time.
* **Verify facts**: Ensure that formatting and markdown structure remain clean.

### C. Automatic Cross-Linking & Indexing
* **Wikilinks / Markdown Links**: Use relative Markdown links or wikilinks (e.g. `[[ConceptName]]` or `[ConceptName](../concepts/ConceptName.md)`) to cross-link pages when one page references another entity or concept.
* **Index Maintenance**: Update `wiki/index.md` or `wiki/Home.md` to link to newly created pages under their appropriate categories (e.g., `# Technologies`, `# People`, `# Projects`).

---

## 3. Wiki Page Templates

### Concept Page Template (`wiki/concepts/Template.md`)
```markdown
# Concept Name

## Overview
A brief, high-level summary of what this concept is.

## Core Principles
- Key principle 1
- Key principle 2

## Applications & Use Cases
- How and where this concept is applied.

## Related Concepts
- [[RelatedConcept1]]
- [[RelatedConcept2]]

## Ingested Sources
* [Source Document Name](../../sources/source-doc.txt) - Ingested on YYYY-MM-DD
```

### Entity Page Template (`wiki/entities/Template.md`)
```markdown
# Entity Name

## Description
Quick summary (e.g., role, organization type, purpose).

## Attributes & Details
- **Type**: (Person / Organization / Software Tool / Repository)
- **Key Relationships**: [[RelatedEntity]]
- **Status/State**: (Active / Deprecated / Ongoing)

## Log of Activities / Mentions
- **YYYY-MM-DD**: Summary of activity or mention from [Source Name](../../sources/source-doc.txt).

## References
* [[RelatedConcept]]
```

---

## 4. Helper Scripts & CLI Integration

As an agent, you can write or execute helper scripts in the `scripts/` folder:
1. **Linter / Broken Link Checker**: A Python script to scan `wiki/**/*.md` and detect broken links or missing files.
2. **Search / Query Tool**: A CLI utility to search the wiki using regex/grep and compile an on-the-fly summary for the user.
3. **Compiler / Auto-Linker**: A script to scan newly added pages, detect terms matching existing page filenames, and automatically insert markdown links to them.
