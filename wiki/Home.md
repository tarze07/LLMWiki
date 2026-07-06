# Welcome to the LLMWiki

This is a local, agent-synthesized knowledge base. Rather than performing raw searches on unorganized source documents every time you ask a question, an **LLMWiki** compiles and organizes knowledge into structured Markdown files.

## Wiki Sections
* **[Alphabetical Index](index.md)**: Categories and A-Z listing of all pages.
* **[Concepts](concepts/)**: Deep dives on technologies, architectures, and theoretical foundations.
* **[Entities](entities/)**: Profiles of people, companies, tools, and projects.

## How It Works
1. **Raw Inputs**: Add documents, logs, or chat transcripts to the `sources/` directory.
2. **AI Synthesis**: Instruct the Antigravity AI agent to "ingest new sources" or use custom workflows to extract entities and concepts.
3. **Structured Storage**: The agent writes clean, interlinked pages in `wiki/entities/` and `wiki/concepts/`.
4. **Maintenance**: Run scripts to rebuild index files or check for broken links.

---

## Helpful Commands
Run the following scripts from the project root:

* **Update the Index**:
  ```bash
  python3 scripts/build_index.py
  ```
* **Verify Links**:
  ```bash
  python3 scripts/link_checker.py
  ```
