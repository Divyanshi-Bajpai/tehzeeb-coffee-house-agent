import os
from google.adk.cli.fast_api import get_fast_api_app

AGENT_DIR = os.path.dirname(os.path.abspath(__file__))

# Allow your chat UI (and local testing) to call this agent
ALLOWED_ORIGINS = ["*"]

# Keep the ADK dev UI available too, alongside your own custom UI
SERVE_WEB_INTERFACE = True

app = get_fast_api_app(
    agents_dir=AGENT_DIR,
    allow_origins=ALLOWED_ORIGINS,
    web=SERVE_WEB_INTERFACE,
)