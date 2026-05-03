from google.adk.runners import Runner

from google.adk.sessions import (
    InMemorySessionService,
)

from app.agents.orchestrator import (
    root_agent,
)

import os 
from app.core.config import settings

os.environ["GOOGLE_API_KEY"] = (
    settings.GOOGLE_API_KEY
)

session_service = InMemorySessionService()


runner = Runner(
    app_name="helix_srop",
    agent=root_agent,
    session_service=session_service,
)