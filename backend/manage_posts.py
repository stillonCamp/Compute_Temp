import os
import json
import frontmatter

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TAXONOMY_PATH = os.path.join(BASE_DIR, "taxonomy.json")
CONTENT_DIR = os.path.join(BASE_DIR, "content")

def load_taxonomy():
    if os.path.exists(TAXONOMY_PATH):
        with open(TAXONOMY_PATH, "r") as f:
            return json.load(f)
    print("❌ taxonomy.json not found!")
    return {}

def select_taxonomy_menu(label, options, current_val):
    """Presents a numbered menu based on live taxonomy.json values."""
    if not options:
        return current_val
        
    print(f"\n--- Select {label} (Current: '{current_val}') ---")
    for idx, option in enumerate(options, 1):
        print(f"[{idx}] {option}")
    print(f"[{len(options) + 1}] Keep Current Value")
    
    while True:
        try:
            choice = int(input(f"Choose an option (1-{len(options) + 1}): "))
            if 1 <= choice <= len(options):
                return options[choice - 1]
            elif choice == len(options) + 1:
                return current_val
        except ValueError:
            pass
        print("⚠️ Invalid choice. Try again.")

def get_all_manuals():
    """Crawls directories and maps out tracked markdown/text files."""
    manuals_tracks = []
    if not os.path.exists(CONTENT_DIR):
        return manuals_tracks

    for root, _, files in os.walk(CONTENT_DIR):
        for file in files:
            if file.startswith('.'):
                continue
            if file.endswith(".md") or file.endswith(".txt"):
                file_path = os.path.join(root, file)
                try:
                    post = frontmatter.load(file_path)
                    manuals_tracks.append({
                        "filename": file,
                        "relative_path": os.path.relpath(file_path, BASE_DIR),
                        "absolute_path": file_path,
                        "title": post.get("title", file),
                        "sector": post.get("sector", ""),
                        "group": post.get("group", ""),
                        "market": post.get("market", ""),
                        "environment": post.get("environment", "")
                    })
                except Exception:
                    pass
    return manuals_tracks

def display_menu():
    print("\n========= SOFTWARE S&P COMMAND INDEX UTILITY =========")
    print("[1] List All Active Manual Records")
    print("[2] Search Records By Title Query")
    print("[3] Read Document Body Text")
    print("[4] Edit Document Metadata Taxonomy")
    print("[5] Delete Manual Document From Disk")
    print("[6] Exit Controller")
    return input("\nSelect system vector (1-6): ").strip()

def list_manuals(manuals):
    print("\n--- Current Indexed Manual Matrix ---")
    for idx, item in enumerate(manuals, 1):
        print(f"[{idx}] {item['title']} -> ({item['relative_path']})")

def run_manager():
    taxonomy = load_taxonomy()
    
    while True:
        manuals = get_all_manuals()
        choice = display_menu()

        if choice == "1":
            if not manuals:
                print("⚠️ No index records discovered inside content subfolders.")
                continue
            list_manuals(manuals)
            input("\nPress Enter to return to main prompt...")

        elif choice == "2":
            query = input("\nEnter search query string: ").strip().lower()
            filtered = [m for m in manuals if query in m['title'].lower()]
            if not filtered:
                print(f"❌ No records matching matrix query: '{query}'")
            else:
                list_manuals(filtered)
            input("\nPress Enter to return to main prompt...")

        elif choice == "3":
            if not manuals:
                print("⚠️ No manuals available to read.")
                continue
            list_manuals(manuals)
            try:
                target = int(input(f"\nSelect target number to view (1-{len(manuals)}): "))
                if 1 <= target <= len(manuals):
                    selected = manuals[target - 1]
                    post = frontmatter.load(selected["absolute_path"])
                    print(f"\n==================== {selected['title'].upper()} ====================")
                    print(f"Metadata Frontmatter: {dict(post.metadata)}")
                    print("----------------------------------------------------------------------")
                    print(post.content)
                    print("======================================================================")
                    input("\nPress Enter to return to main prompt...")
            except (ValueError, KeyError):
                print("❌ Operational vector error: Invalid choice selection.")

        elif choice == "4":
            if not manuals:
                print("⚠️ No documents available to modify.")
                continue
            list_manuals(manuals)
            try:
                target = int(input(f"\nSelect index to EDIT taxonomies (1-{len(manuals)}): "))
                if 1 <= target <= len(manuals):
                    selected = manuals[target - 1]
                    post = frontmatter.load(selected["absolute_path"])
                    
                    print(f"\nModifying: {selected['title']}")
                    
                    # Title remains open text input
                    new_title = input(f"New Title [{post.get('title')}]: ").strip()
                    if new_title: 
                        post["title"] = new_title
                    
                    # Categories force exact selection choices from taxonomy rules
                    post["sector"] = select_taxonomy_menu("Sector", taxonomy.get("sectors", []), post.get("sector", ""))
                    post["group"] = select_taxonomy_menu("Industry Group", taxonomy.get("groups", []), post.get("group", ""))
                    post["market"] = select_taxonomy_menu("Market Focus", taxonomy.get("markets", []), post.get("market", ""))
                    post["environment"] = select_taxonomy_menu("Target Environment", taxonomy.get("environments", []), post.get("environment", ""))
                    
                    with open(selected["absolute_path"], "wb") as f:
                        frontmatter.dump(post, f)
                    print("\n✨ Document metadata stream rewritten successfully!")
            except Exception as e:
                print(f"❌ Write cycle crash: {e}")
            input("\nPress Enter to return to main prompt...")

        elif choice == "5":
            if not manuals:
                print("⚠️ No documents available to purge.")
                continue
            list_manuals(manuals)
            try:
                target = int(input(f"\nSelect target index to PERMANENTLY DELETE (1-{len(manuals)}): "))
                if 1 <= target <= len(manuals):
                    selected = manuals[target - 1]
                    confirm = input(f"☢️ Confirm destruction of {selected['filename']}? (y/N): ").strip().lower()
                    if confirm == 'y':
                        os.remove(selected["absolute_path"])
                        print(f"💥 Destroyed asset from stream path target: {selected['relative_path']}")
            except (ValueError, KeyError):
                print("❌ Action cancellation: Target parameters not aligned.")

        elif choice == "6":
            print("👋 Terminating Index Command Utility Session.")
            break
        else:
            print("⚠️ Code segment choice unrecognized.")

if __name__ == "__main__":
    run_manager()