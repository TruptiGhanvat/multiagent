import os
import yaml
import requests
from dotenv import load_dotenv
import streamlit as st

# -------------------- Load Keys --------------------
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# -------------------- Load YAML --------------------
with open("crew_config/agents.yaml", "r", encoding="utf-8") as f:
    agents_config = yaml.safe_load(f)

with open("crew_config/tasks.yaml", "r", encoding="utf-8") as f:
    tasks_config = yaml.safe_load(f)

# -------------------- API Helpers --------------------
def call_groq(model, messages):
    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {"Authorization": f"Bearer {GROQ_API_KEY}", "Content-Type": "application/json"}
    return requests.post(url, json={"model": model, "messages": messages}, headers=headers)

def call_openai(model, messages):
    url = "https://api.openai.com/v1/chat/completions"
    headers = {"Authorization": f"Bearer {OPENAI_API_KEY}", "Content-Type": "application/json"}
    return requests.post(url, json={"model": model, "messages": messages}, headers=headers)


# -------------------- Streamlit UI --------------------
st.set_page_config(page_title="AI Multi-Agent To-Do", page_icon="🤖", layout="wide")
st.title("🤖 AI Multi-Agent To-Do Assistant")

if "todo_list" not in st.session_state:
    st.session_state.todo_list = []

new_task = st.text_input("✍ Add new task")
selected_agent = st.selectbox("Select agent for this task", [a["name"] for a in agents_config["agents"]])

if st.button("➕ Add Task"):
    st.session_state.todo_list.append({"task": new_task, "agent": selected_agent})
    st.success(f"Added with Agent → {selected_agent}")

# Show tasks
st.subheader("📌 Your Tasks")
for i, item in enumerate(st.session_state.todo_list):
    st.write(f"**{i+1}. {item['task']}** — _Agent:_ **{item['agent']}**")

# -------------------- Run AI for all tasks --------------------
if st.button("🚀 Run AI Agents"):
    st.subheader("🔍 Processing all tasks...")
    
    for item in st.session_state.todo_list:

        task_text = item["task"]
        agent_name = item["agent"]

        # find agent
        agent = next(a for a in agents_config["agents"] if a["name"] == agent_name)

        # system prompt
        messages = [
            {"role": "system", "content": agent["system_prompt"]},
            {"role": "user", "content": task_text}
        ]

        # call correct provider
        if agent["provider"] == "groq":
            response = call_groq(agent["model"], messages)
        else:
            response = call_openai(agent["model"], messages)

        # output
        if response.status_code == 200:
            ans = response.json()["choices"][0]["message"]["content"]

            st.markdown(f"""
### 🟢 Task Completed
**Task:** {task_text}  
**Agent:** {agent_name}  

**Output:**  
{ans}

---
""")

        else:
            st.error(f"❌ Error for task: {task_text}")
            st.write(response.text)
