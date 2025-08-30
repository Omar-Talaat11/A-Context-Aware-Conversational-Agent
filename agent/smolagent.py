from tools.smolagent_tools import *
from smolagents import CodeAgent


class SmolAgent:
    def __init__(self, agent, prompt):
        self.agent = agent
        self.prompt = prompt
    
    def run(self,Input):
        system_prompt = self.prompt.format(input = Input)
        result = self.agent.run(system_prompt)
        return result


def build_agent(llm, tools):
    agent = CodeAgent(tools=tools,model = llm,)
    
    system_prompt_template = open("prompts/smolagent_prompt.txt").read()
    system_prompt = system_prompt_template.format(
                        input="{input}",
                        tools = ", ".join([t.name for t in tools]),
                        tool_names=", ".join([t.name for t in tools])
                    )
    
    myAgent = SmolAgent(agent,system_prompt)
    return myAgent




