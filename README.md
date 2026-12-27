# Search Agent
 
A research assistant built with LangChain and OpenAI that searches for information on a topic and returns a structured summary with sources.
 
## Features
 
- Web search and Wikipedia lookup
- Tool calling with a LangChain agent
- Structured output using Pydantic (topic, summary, sources, tools used)
- Saves research results
- Dependency management with uv
 
## Setup
 
```bash
uv sync
```
 
If the project has no `pyproject.toml` yet:
 
```bash
uv init
uv add langchain langchain-openai pydantic python-dotenv
```
 
Also `uv add` any packages that `tools.py` imports.
 
Create a `.env` file:
 
```bash
OPENAI_API_KEY=your-key-here
```
 
## Run
 
```bash
uv run main.py
```
 