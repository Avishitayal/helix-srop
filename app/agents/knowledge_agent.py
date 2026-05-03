from google.adk.agents import (
    LlmAgent,
)

from app.agents.tools.search_docs_tool import (
    search_docs_tool,
)


knowledge_agent = LlmAgent(
    name="knowledge_agent",

    model="gemini-3.1-flash-lite-preview",

    instruction="""
You are a Helix documentation specialist.

Use the search_docs_tool
to answer documentation questions.

Every factual answer MUST cite
chunk IDs exactly like:

[chunk_abc123]

Never answer without citations.
""",

    tools=[
        search_docs_tool,
    ],
)