from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from langchain.agents import create_agent
from langchain.agents.structured_output import ProviderStrategy
from tools import search_tool, wiki_tool, save_tool

load_dotenv()

class ResearchResponse(BaseModel):
    topic: str
    summary: str
    sources: list[str]
    tools_used: list[str]

llm = ChatAnthropic(model="claude-sonnet-5-6", max_tokens=4096)

llmOpenAI = ChatOpenAI(
    model="gpt-6.2-sol",
    max_tokens=4096,
    use_responses_api=True,
)

agent = create_agent(
    model=llm,
    tools=[search_tool, wiki_tool, save_tool],
    system_prompt=(
        "You are a research assistant that helps generate a research paper. "
        "Answer the user's query and use the tools as needed."
    ),
    response_format=ProviderStrategy(ResearchResponse),
)

query = input("What can I help you research? ")
result = agent.invoke({"messages": [{"role": "user", "content": query}]})
print(result["structured_response"])