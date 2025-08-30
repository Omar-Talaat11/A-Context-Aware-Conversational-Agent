from langchain.tools import Tool
from langchain.prompts import PromptTemplate
from langchain.schema.output_parser import StrOutputParser

def build_context_presence_tool(llm):
    prompt = PromptTemplate.from_template(open("prompts/context_judge_prompt.txt").read()) # Read the prompt
    chain = prompt | llm | StrOutputParser() # Construct the chain
    
    return Tool.from_function( # Construct tool object
        func=chain.invoke,
        name="ContextPresenceJudge",
        description=
        """
            Used at the beginning to check if the context is present in user input or not.
            Input : User Prompt + The complete context string retrieved by WebSearchTool if it is used
        """
    )