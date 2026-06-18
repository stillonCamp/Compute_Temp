import os
import json
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TAXONOMY_PATH = os.path.join(BASE_DIR, "taxonomy.json")
CONTENT_DIR = os.path.join(BASE_DIR, "content")

def load_taxonomy():
    if os.path.exists(TAXONOMY_PATH):
        with open(TAXONOMY_PATH, "r") as f:
            return json.load(f)
    print("❌ taxonomy.json not found! Please ensure it exists.")
    return {}

def select_from_menu(label, options):
    """Presents a clean terminal menu to select taxonomy tags."""
    print(f"\n--- Select {label} ---")
    for idx, option in enumerate(options, 1):
        print(f"[{idx}] {option}")
    print(f"[{len(options) + 1}] None / Skip")
    
    while True:
        try:
            choice = int(input(f"Choose an option (1-{len(options) + 1}): "))
            if 1 <= choice <= len(options):
                return options[choice - 1]
            elif choice == len(options) + 1:
                return ""
        except ValueError:
            pass
        print("⚠️ Invalid choice. Try again.")

def create_post():
    print("🚀 Software S&P Index - Document Generator")
    taxonomy = load_taxonomy()
    if not taxonomy:
        return

    # 1. Gather Metadata via Prompts
    title = input("\nEnter Document Title: ").strip()
    if not title:
        print("❌ Title cannot be empty.")
        return
        
    description = input("Enter Short Description: ").strip()
    
    # 2. Interactive Taxonomy Selection
    sector = select_from_menu("Sector", taxonomy.get("sectors", []))
    group = select_from_menu("Industry Group", taxonomy.get("groups", []))
    market = select_from_menu("Market Focus", taxonomy.get("markets", []))
    environment = select_from_menu("Target Environment", taxonomy.get("environments", []))

    # 3. Determine Directory Tree Placement
    # We default to a standardized fallback if sector/market aren't fully selected
    folder_sector = sector.lower().replace(" ", "_") if sector else "unassigned"
    folder_market = market.lower().replace(" ", "_") if market else "general"
    
    target_dir = os.path.join(CONTENT_DIR, folder_sector, folder_market)
    os.makedirs(target_dir, exist_ok=True)

    # 4. Standardize Filename
    filename = title.lower().replace(" ", "_").replace("/", "-") + ".md"
    file_path = os.path.join(target_dir, filename)

    # 5. Build Frontmatter Structure
    markdown_template = f"""---
title: "{title}"
description: "{description}"
sector: "{sector}"
group: "{group}"
market: "{market}"
environment: "{environment}"
date_created: "{datetime.now().strftime('%Y-%m-%d')}"
---

# {title}

Enter your full markdown software guide or snippet details right here.
"""

    # 6. Write File to Disk
    try:
        with open(file_path, "w") as f:
            f.write(markdown_template)
        print(f"\n✨ Successfully generated new index entry!")
        print(f"📍 Location: {os.path.relpath(file_path, BASE_DIR)}")
    except Exception as e:
        print(f"❌ Failed to write file: {e}")

if __name__ == "__main__":
    create_post()