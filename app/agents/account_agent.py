from google.adk.agents import LlmAgent

from app.agents.tools.account_tools import (
    get_recent_builds,
    get_account_status,
)


account_agent = LlmAgent(
    name="account_agent",

    model="gemini-3.1-flash-lite-preview",

    instruction="""
You are a Helix account support specialist.

Help users with:
- builds
- account status
- plan details
""",

    tools=[
        get_recent_builds,
        get_account_status,
    ],
)