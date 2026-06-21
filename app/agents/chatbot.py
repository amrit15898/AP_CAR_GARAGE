import os
from langchain_google_genai import ChatGoogleGenerativeAI

# FIX: Import legacy executors from the classic compatibility library
from langchain_classic.agents import AgentExecutor, create_tool_calling_agent

from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from app.agents.tools import get_available_mechanics_by_experise
from app.agents.prompts import SYSTEM_PROMPT


def get_chat_agent():
    # 1. Initialize Gemini Model (Using gemini-2.5-flash for speed and lower latency)
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash", 
        max_output_tokens=1024,
        temperature=0,
        google_api_key=os.getenv("GEMINI_API_KEY")
    )

    # 2. Bind your custom database tool
    tools = [get_available_mechanics_by_experise]

    # 3. Define the conversation framework prompt layout
    prompt = ChatPromptTemplate.from_messages([
        ("system", SYSTEM_PROMPT),
        MessagesPlaceholder(variable_name="chat_history"),
        ("human", "{input}"),
        MessagesPlaceholder(variable_name="agent_scratchpad"),
    ])

    # 4. Construct the standard tool calling agent loop compatible with Gemini
    agent = create_tool_calling_agent(llm, tools, prompt)

    # 5. Return the execution runtime wrapper
    return AgentExecutor(agent=agent, tools=tools, verbose=True)