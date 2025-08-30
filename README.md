# 🚀 Chat with Your Context – Context-Aware Conversational Agent

A smart chatbot that answers questions based on provided or retrieved context.

Deployed with Flask, and implemented with two interchangeable agent backends:

LangChain Agent

SmolAgents Agent

## 🧠 How It Works

Unlike rule-based chatbots, this system uses an agentic approach: the chatbot dynamically decides which tools to use for each user query.

Workflow:

1. Judge if context is provided
2. Fetch missing context via web search
3. Check if context is relevant
4. Split query from context
5. Answer using the chosen agent (LangChain or SmolAgents)

## 🧰 Core Tools
### Tool : Role

🕵️ Context Presence Judge :	        Detects if user input includes context

🌐 Web Search Tool : 	               Retrieves missing background info

🎯 Context Relevance Checker :  	   Validates if context matches the question

✂️ Context Splitter :	               Separates question from background info

## 🖥️ Project Structure
langchain_chat_with_context/

├── agent/                 # Agent runner scripts (LangChain & SmolAgents)

├── tools/                 # Context tools

├── prompts/               # Prompt templates

├── ui/                    # Flask frontend

├── main.py                # Flask entrypoint

└── README.md              # This file


## 🚀 Running the App

Start the Flask server:

python main.py

The app runs locally at:
👉 http://127.0.0.1:5000

## 🔄 Switching Between Agents

In main.py (or your Flask routes), you can toggle the backend:

LangChain Agent

run_langChainAgent()

SmolAgents Agent

run_SmolAgentsAgent()


Uncomment the desired agent to use it.

## 🧪 Example Usage

User:

Tell me how attention mechanisms are used.


Agent Flow:

Context Judge → missing

Web Search Tool → fetches info

Relevance Checker → validates

Context Splitter → extracts question

LLM → generates detailed answer

## ✅ Features

Context-aware question answering

Modular tools for reusability

Works with LangChain or SmolAgents

Flask-deployed, easy to integrate with web UI