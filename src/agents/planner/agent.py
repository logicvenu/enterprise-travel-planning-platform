from google.adk.agents import Agent

from .prompts import PLANNER_INSTRUCTION

root_agent = Agent(
    name="planner_agent",
    model="gemini-2.5-flash",
    description="Enterprise Travel Planning Orchestrator",
    instruction=PLANNER_INSTRUCTION,
)