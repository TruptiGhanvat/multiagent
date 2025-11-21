import json, os
STORE = "storage.json"

def load_store():
    if not os.path.exists(STORE):
        return {"todos": []}
    with open(STORE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_store(data):
    with open(STORE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def add_todo(title, description, priority="Normal"):
    data = load_store()
    todo = {
        "id": len(data["todos"]) + 1,
        "title": title,
        "description": description,
        "priority": priority,
        "status": "open"
    }
    data["todos"].append(todo)
    save_store(data)
    return todo
