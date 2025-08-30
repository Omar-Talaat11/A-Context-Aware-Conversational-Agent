from smolagents import tool, OpenAIServerModel
import requests

llm = OpenAIServerModel(
    model_id="llama3",                         # the name of the model you pulled in Ollama
    api_base="http://localhost:11434/v1",      # Ollama’s OpenAI-compatible endpoint
    api_key="none"                             # Ollama doesn’t need a key, but param is required
)


@tool
def context_presence_tool(arg: str) -> str:
    """
    Check if context is present in the input.

    This tool is always the first step. It verifies whether the user input
    already contains useful context or not.

    Args:
        arg (str): User query along with any retrieved context string.

    Returns:
        str: Model's decision/judgment about whether context is present.
    """
    template = open("prompts/context_judge_prompt.txt").read()
    formatted_prompt = template.format(input=arg)

    response = llm([
        {"role": "system", "content": "You are a helpful context presence judge."},
        {"role": "user", "content": formatted_prompt}
    ])
    return response.content


@tool
def context_relevance_tool(arg: str) -> str:
    """
    Judge if the given context is relevant to the query.

    This tool is used only after context splitting. It ensures that the
    retrieved or provided context is actually related to the user query.

    Args:
        arg (str): User query combined with the context string.

    Returns:
        str: Model's decision/judgment about context relevance.
    """
    template = open("prompts/context_relevance_prompt.txt").read()
    formatted_prompt = template.format(input=arg)

    response = llm([
        {"role": "system", "content": "You are a helpful context relevance judge."},
        {"role": "user", "content": formatted_prompt}
    ])
    return response.content


@tool
def context_splitter_tool(arg: str) -> str:
    """
    Split input into query and context.

    If the input contains both a query and extra context (retrieved or provided),
    this tool separates them into distinct parts.

    Args:
        arg (str): User query plus any additional context.

    Returns:
        str: Structured representation of query and context.
    """
    template = open("prompts/context_splitter_prompt.txt").read()
    formatted_prompt = template.format(input=arg)

    response = llm([
        {"role": "system", "content": "You are a helpful context splitter."},
        {"role": "user", "content": formatted_prompt}
    ])
    return response.content


@tool
def web_search_tool(arg: str) -> str:
    """
    Perform a web search to retrieve missing context.

    This tool is used when no context is present. It queries the Tavily API
    to retrieve relevant context snippets for the user query.

    Args:
        arg (str): User query string.

    Returns:
        str: Concatenated content of the top search results.
    """
    res = requests.post(
        "https://api.tavily.com/search",
        headers={"Authorization": "Bearer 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"},
        json={"query": arg}
    )
    result_string = "\n".join(res.json()["results"][i]["content"] for i in range(3))
    return result_string
