#!/usr/bin/env python3
import os
import re

WIKI_DIR = os.path.join(os.path.dirname(__file__), "..", "wiki")
INDEX_PATH = os.path.join(WIKI_DIR, "index.md")

def get_title(filepath):
    """Extracts the first H1 header as the title, or falls back to filename."""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            for line in f:
                if line.startswith('# '):
                    return line.strip('# \n')
    except Exception:
        pass
    return os.path.splitext(os.path.basename(filepath))[0]

def scan_section(subdir):
    path = os.path.join(WIKI_DIR, subdir)
    if not os.path.exists(path):
        return []
    
    pages = []
    for root, _, files in os.walk(path):
        for file in files:
            if file.endswith('.md') and file != 'Template.md':
                full_path = os.path.join(root, file)
                rel_path = os.path.relpath(full_path, WIKI_DIR)
                title = get_title(full_path)
                pages.append((title, rel_path))
    return sorted(pages, key=lambda x: x[0].lower())

def generate_index():
    entities = scan_section("entities")
    concepts = scan_section("concepts")
    
    content = []
    content.append("# LLMWiki Index")
    content.append("\nThis index is automatically compiled from the pages in the wiki.\n")
    
    content.append("## Concepts")
    if concepts:
        for title, rel_path in concepts:
            content.append(f"- [{title}]({rel_path})")
    else:
        content.append("- *No concepts compiled yet.*")
        
    content.append("\n## Entities")
    if entities:
        for title, rel_path in entities:
            content.append(f"- [{title}]({rel_path})")
    else:
        content.append("- *No entities compiled yet.*")
        
    # General A-Z list
    all_pages = sorted(entities + concepts, key=lambda x: x[0].lower())
    content.append("\n## Alphabetical Listing (A-Z)")
    if all_pages:
        current_letter = ""
        for title, rel_path in all_pages:
            first_letter = title[0].upper() if title else ""
            if first_letter != current_letter and first_letter.isalnum():
                current_letter = first_letter
                content.append(f"\n### {current_letter}")
            content.append(f"- [{title}]({rel_path})")
    else:
        content.append("- *No pages available.*")
        
    # Write to index.md
    with open(INDEX_PATH, 'w', encoding='utf-8') as f:
        f.write("\n".join(content) + "\n")
        
    print(f"Successfully generated index at: {INDEX_PATH}")

if __name__ == "__main__":
    generate_index()
