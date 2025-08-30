from langchain.tools import Tool
from langchain.prompts import PromptTemplate
from langchain.schema.output_parser import StrOutputParser

def build_context_splitter_tool(llm):
    prompt = PromptTemplate.from_template(open("prompts/context_splitter_prompt.txt").read()) # Read the prompt
    chain = prompt | llm | StrOutputParser() # Construct the chain

    return Tool.from_function( # Construct tool object
        func=chain.invoke,
        name="ContextSplitter",
        description=
        """
            If there is context present or WebSearchTool retrieved context , Split the input into query and context.
            Input : User query + The complete context string retrieved by WebSearchTool if it is used
        """
    )