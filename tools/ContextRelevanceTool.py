from langchain.tools import Tool
from langchain.prompts import PromptTemplate
from langchain.schema.output_parser import StrOutputParser

# Define tool
def build_context_relevance_tool(llm):
    prompt = PromptTemplate.from_template(open("prompts/context_relevance_prompt.txt").read()) # Read the prompt
    chain = prompt | llm | StrOutputParser() # Construct the chain
    
    return Tool.from_function( # Construct tool object
        func=chain.invoke,
        name="ContextRelevanceJudge",
        description=
        """
            only after input is split into query and context by ContextSplitter, Checks if context is relevant to user input.
            Input : Query string and complete context string
        """
    )