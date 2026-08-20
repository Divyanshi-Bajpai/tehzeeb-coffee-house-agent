Tehzeeb Coffee House — AI Customer Agent



A multi-agent, RAG-style customer service assistant for a coffee shop, built with Google's Agent Development Kit (ADK) and deployed on Cloud Run. Built as part of Track 1 (Build and Deploy a Customer-Facing AI Agent) for the Google Cloud Gen AI Academy — APAC Edition, Cohort 3.



What makes this different



Most Track 1 submissions likely use a single flat agent with a couple of tools. This project goes further:



Multi-agent orchestration — a root agent (coffee\_shop\_agent) delegates to two specialist sub-agents (menu\_agent, hours\_agent) based on what the customer is asking, rather than handling everything in one flat prompt.

Hyperlocal persona — the agent speaks in a warm, English-primary voice with light, deliberate Hindi flavor (a handful of words per reply, e.g. "Bilkul!", "Ekdum sahi") — rooted in the shop's fictional Lucknow setting, rather than a generic global-English assistant.

Graceful out-of-scope handling — when a customer asks something no tool can actually answer (e.g. "can you extend your hours for a special request?"), the root agent recognizes this and answers directly and honestly, instead of endlessly delegating between sub-agents in a routing loop (a real failure mode this project hit and fixed during development).

Custom branded frontend — a fully custom chat interface (tehzeeb\_coffee\_house.html), designed around Lucknow's Nawabi/chikankari visual heritage, rather than the default ADK developer UI.

Architecture

Browser (custom chat UI)

&#x20;       │  POST /run

&#x20;       ▼

Cloud Run (main.py → FastAPI app via ADK)

&#x20;       │

&#x20;       ▼

coffee\_shop\_agent (root, orchestrator)

&#x20;       │

&#x20;  ┌────┴────┐

&#x20;  ▼         ▼

menu\_agent  hours\_agent

&#x20;  │            │

&#x20;  ▼            ▼

get\_menu\_item        check\_opening\_hours

suggest\_pairing

check\_weather\_suggestion



Each sub-agent has its own tools (plain Python functions) that the Gemini model can call when it needs real data — prices, pairings, weather-based suggestions, or opening hours — rather than guessing from memory.



Project structure

coffee\_agent/

├── \_\_init\_\_.py       # marks the folder as an ADK-loadable package

└── agent.py           # all agent definitions, tools, and instructions

main.py                 # custom FastAPI entrypoint (enables CORS for the custom UI)

requirements.txt         # dependencies (google-adk, uvicorn)

.gitignore

Running locally

bash

pip install google-adk

adk web



Then open the local URL it prints (usually http://127.0.0.1:8000).



Deploying

bash

gcloud run deploy --source .



This uses main.py (rather than the ADK default entrypoint) specifically so that CORS is enabled for the custom frontend to call the deployed agent.



Tech stack

Google ADK (Agent Development Kit) — agent orchestration and tool calling

Gemini 2.5 Flash — the underlying model

Cloud Run — serverless hosting

FastAPI / Uvicorn — the web server layer under ADK

Vanilla HTML/CSS/JS — custom frontend, no framework dependencies



Built by Divyanshi Bajpai for Gen AI Academy APAC Edition, Cohort 3.

