# crew_run.py
from crewai import Agent, Task, Crew

# -------------------------
# Build Single Agent
# -------------------------
def build_agent():
    agent = Agent(
        role="Smart Assistant",
        goal="Give direct, clean helpful responses.",
        backstory="You solve tasks exactly as the user requests.",
        verbose=True
    )
    return agent

# -------------------------
# Kickoff Single Task
# -------------------------
def kickoff_task(user_task_description):

    agent = build_agent()

    task = Task(
        description=user_task_description,
        expected_output="A usefu" \
        "l and direct response.",
        agent=agent,
        output_format="raw"
    )

    crew = Crew(
        agents=[agent],
        tasks=[task]
    )

    # VERY IMPORTANT → Works on your CrewAI version
    result = crew.kickoff()

    # Extract clean final answer
    try:
        return result.tasks_output[0].raw
    except:
        return "No answer returned."
