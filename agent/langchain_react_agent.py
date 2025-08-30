from langchain.prompts import PromptTemplate
from langchain.agents import create_react_agent, AgentExecutor


def build_agent(llm, tools):
    prompt = PromptTemplate.from_template(open("prompts/agent_prompt.txt").read())
    agent = create_react_agent(llm, tools, prompt)
    agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)
    return agent_executor



