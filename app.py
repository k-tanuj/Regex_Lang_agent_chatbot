from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import os

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_classic.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.prompts import ChatPromptTemplate

from tools import calculator, word_counter

# Load API Key
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# Gemini Model
llm = ChatGoogleGenerativeAI(
    model="gemini-3.1-flash-lite",   # Use a valid Gemini model
    google_api_key=GOOGLE_API_KEY,
    temperature=0
)

# Tools
tools = [calculator, word_counter]

# Prompt
prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """You are a helpful AI assistant.

            You can answer questions using your own knowledge.

            Use tools only when necessary.

            If a question requires calculations, use the calculator tool.

            If a question requires counting words, use the word_counter tool.
            """
        ),

        ("human", "{input}"),
        ("placeholder", "{agent_scratchpad}")
    ]
)

# Create Agent
agent = create_tool_calling_agent(
    llm=llm,
    tools=tools,
    prompt=prompt
)

# Agent Executor
agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True
)

# Function to get response
def my_output(query):

    result = agent_executor.invoke({"input": query})

    output = result["output"]

    # Handle Gemini content blocks
    if isinstance(output, list):
        text = ""

        for item in output:
            if isinstance(item, dict):
                text += item.get("text", "")

        return text

    return str(output)


# Streamlit UI
st.set_page_config(page_title="Lang Agent")

st.title("LANG AGENT")

query = st.text_input("Enter your query:")

if st.button("Ask Agent"):

    if query.strip():

        response = my_output(query)

        st.subheader("Agent Response:")
        st.write(response)