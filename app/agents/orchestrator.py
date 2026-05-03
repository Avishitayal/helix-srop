from google.adk.agents import LlmAgent
from google.adk.tools.agent_tool import AgentTool

from app.agents.knowledge_agent import (
    knowledge_agent,
)

from app.agents.account_agent import (
    account_agent,
)


root_agent = LlmAgent(
    name="srop_root",

    model="gemini-2.5-flash",

    instruction="""
You are the Helix AI support orchestrator.

Route documentation questions
to the knowledge agent.

Route account/build questions
to the account agent.
""",

    tools=[
        AgentTool(
            agent=knowledge_agent,
        ),
        AgentTool(
            agent=account_agent,
        ),
    ],
)