## Web Search :
from langchain_community.tools import DuckDuckGoSearchRun

search_tool=DuckDuckGoSearchRun()

result=search_tool.invoke("What is Today's News")

print(result)

## Shell-Tool :

