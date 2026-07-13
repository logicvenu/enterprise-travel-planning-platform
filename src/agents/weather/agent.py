from google.adk.agents import Agent

from .prompts import WEATHER_AGENT_PROMPT

weather_agent = Agent(
    name="weather_agent",
    model="gemini-2.5-flash",
    description="Weather Specialist",
    instruction=WEATHER_AGENT_PROMPT,
)