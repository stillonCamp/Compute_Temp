import os
import json
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import frontmatter

app = FastAPI(title="Software S&P Index Engine")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 1. DEFINE ALL PATHS (FIXED: Added the missing frontend data path variable)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CONTENT_DIR = os.path.join(BASE_DIR, "content")
TAXONOMY_PATH = os.path.join(BASE_DIR, "taxonomy.json")
FRONTEND_DATA_PATH = os.path.join(os.path.dirname(BASE_DIR), "frontend", "js", "data-stream.js")

def load_taxonomy():
    """Reads the master S&P category map."""
    if os.path.exists(TAXONOMY_PATH):
        with open(TAXONOMY_PATH, "r") as f:
            return json.load(f)
    return {}

def parse_manuals():
    """Crawls folders, parses metadata headers, and aggregates all manuals."""
    manuals_list = []
    
    if not os.path.exists(CONTENT_DIR):
        return manuals_list

    for root, dirs, files in os.walk(CONTENT_DIR):
        for file in files:
            if file.startswith('.'):
                continue
            if file.endswith(".md") or file.endswith(".txt"):
                file_path = os.path.join(root, file)
                
                try:
                    post = frontmatter.load(file_path)
                    manual_data = post.metadata
                    manual_data["content"] = post.content
                    
                    if "id" not in manual_data:
                        manual_data["id"] = os.path.splitext(file)[0]
                        
                    manuals_list.append(manual_data)
                except Exception as e:
                    print(f"⚠️ Error parsing file {file}: {e}")
                    
    return manuals_list

def export_static_data_stream():
    """Compiles payload and dumps it directly into the frontend directory."""
    payload = {
        "taxonomy": load_taxonomy(),
        "manuals": parse_manuals()
    }
    try:
        os.makedirs(os.path.dirname(FRONTEND_DATA_PATH), exist_ok=True)
        with open(FRONTEND_DATA_PATH, "w") as f:
            f.write(f"export const PLATFORM_DATA = {json.dumps(payload, indent=2)};")
        print("⚡ Data Stream Synchronized with Frontend successfully.")
    except Exception as e:
        print(f"❌ Failed to stream data to frontend: {e}")

@app.get("/api/data")
def get_platform_data():
    """The single entry-point API endpoint that feeds your frontend."""
    return {
        "taxonomy": load_taxonomy(),
        "manuals": parse_manuals()
    }

# Run data sync immediately whenever python boots up or runs as main module
export_static_data_stream()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)