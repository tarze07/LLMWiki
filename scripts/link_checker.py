#!/usr/bin/env python3
import os
import re

WIKI_DIR = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "wiki"))

def find_md_files(directory):
    md_files = []
    for root, _, files in os.walk(directory):
        for file in files:
            if file.endswith('.md'):
                md_files.append(os.path.join(root, file))
    return md_files

def check_links():
    md_files = find_md_files(WIKI_DIR)
    
    # Store clean filenames (lowercase, without extension) mapping to their full relative path
    all_files_map = {}
    for f in md_files:
        rel = os.path.relpath(f, WIKI_DIR)
        name = os.path.splitext(os.path.basename(f))[0].lower()
        if name not in all_files_map:
            all_files_map[name] = []
        all_files_map[name].append(rel)
        
    broken_links_count = 0
    checked_files_count = 0
    
    print(f"Scanning wiki links in {WIKI_DIR}...")
    
    for filepath in md_files:
        checked_files_count += 1
        rel_filepath = os.path.relpath(filepath, WIKI_DIR)
        file_dir = os.path.dirname(filepath)
        
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
        except Exception as e:
            print(f"Error reading {rel_filepath}: {e}")
            continue
            
        # 1. Check Wikilinks: [[TargetPage]] or [[TargetPage|Display Text]]
        wikilinks = re.findall(r'\[\[([^\]|]+)(?:\|[^\]]+)?\]\]', content)
        for link in wikilinks:
            link_clean = link.strip().lower()
            if not link_clean:
                continue
            
            # Check if this name exists in our map
            if link_clean not in all_files_map:
                print(f"Broken Wikilink in [{rel_filepath}]: [[{link}]] (No matching page found)")
                broken_links_count += 1
                
        # 2. Check standard Markdown links: [Text](URL or Path)
        # We only check local relative paths (do not check external HTTP links)
        md_links = re.findall(r'\[[^\]]*\]\(([^)]+)\)', content)
        for link in md_links:
            # Ignore web URLs, anchors, mailto
            if link.startswith(('http://', 'https://', 'mailto:', '#')):
                continue
            
            # Remove query parameters or anchors in local paths
            path_part = link.split('#')[0].split('?')[0]
            if not path_part:
                continue
                
            # Resolve path relative to current file's directory
            target_abs = os.path.normpath(os.path.join(file_dir, path_part))
            
            if not os.path.exists(target_abs):
                print(f"Broken Link in [{rel_filepath}]: ({link}) -> Targets missing file: {path_part}")
                broken_links_count += 1
                
    print(f"\nScan complete. Checked {checked_files_count} files.")
    if broken_links_count == 0:
        print("All links are valid! 🎉")
    else:
        print(f"Found {broken_links_count} broken link(s). ⚠️")

if __name__ == "__main__":
    check_links()
