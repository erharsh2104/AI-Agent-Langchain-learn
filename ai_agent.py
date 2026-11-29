from langchain_groq import ChatGroq
from langchain_core.tools import tool
import requests
from langchain_community.tools import DuckDuckGoSearchRun
from dotenv import load_dotenv

load_dotenv()

model=ChatGroq(model='openai/gpt-oss-20b')

from langchain_classic.agents import create_react_agent, AgentExecutor
from langchain_classic import hub

from langsmith import Client

client = Client()
prompt = client.pull_prompt(
    "hwchase17/react",
    dangerously_pull_public_prompt=True,
)

search_tool=DuckDuckGoSearchRun()

agent=create_react_agent(llm=model,tools=[search_tool],prompt=prompt)

agent_executor=AgentExecutor(agent=agent,tools=[search_tool],verbose=True)

response=agent_executor.invoke({'input':'3 ways to visit Gokarna from Raichur'})

print(response['output'])
