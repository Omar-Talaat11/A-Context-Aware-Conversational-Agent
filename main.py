from langchain_community.llms import Ollama
from langchain_openai import ChatOpenAI
from tools.ContextPresenceTool import build_context_presence_tool
from tools.ContextRelevanceTool import build_context_relevance_tool
from tools.ContextSplitterTool import build_context_splitter_tool
from tools.WebSearchTool import WebSearchTool_Tavily
from agent.langchain_react_agent import build_agent
from ui.flask import beginUI
from tools.smolagent_tools import *
from smolagents import OpenAIServerModel,InferenceClientModel
from agent.smolagent import build_agent

### Method 1: Using LangChain ###
def run_langChainAgent():
    # Load Model
    llm = Ollama(
        model="llama3",
        temperature = 0
    )

    # llm = ChatOpenAI(
    #     model="meta-llama/Meta-Llama-3.1-70B-Instruct-Turbo",
    #     openai_api_key="tgp_v1_vXycNuHDx3NaaFgLS3nsNAxLbszJ1riq2Vng9zXs8q0",
    #     openai_api_base="https://api.together.xyz/v1",   # example provider
    #     temperature = 0,
    # )

    tools = [
        build_context_presence_tool(llm),
        WebSearchTool_Tavily,
        build_context_relevance_tool(llm),
        build_context_splitter_tool(llm)
    ]
    agent_executor = build_agent(llm,tools)

    beginUI(agent_executor,"LangChain")


### Method 2: Using SmolAgents ###
def run_SmolAgentsAgent():
    llm = OpenAIServerModel(
        model_id="llama3",                         # the name of the model you pulled in Ollama
        api_base="http://localhost:11434/v1",      # Ollama’s OpenAI-compatible endpoint
        api_key="none"                             # Ollama doesn’t need a key, but param is required
    )
    
    # llm  = InferenceClientModel(model_id='Qwen/Qwen2.5-Coder-32B-Instruct',
    #                             api_key="your_key")
    
    Tools=[context_presence_tool,context_relevance_tool,context_splitter_tool,web_search_tool]

    agent_executor = build_agent(llm,Tools)

    beginUI(agent_executor,"SmolAgents")
    
  
if __name__ == "__main__":  
    ### Method 1: Using LangChain ###
    # run_langChainAgent()


    ### Method 2: Using SmolAgents ###
    run_SmolAgentsAgent()