"""
chat_engine.py
--------------
Core AI logic — LLM + conversation memory.

Uses the modern LangChain approach (v0.3+):
- ChatGoogleGenerativeAI as the LLM
- Manual message history list instead of ConversationChain
  (ConversationChain was deprecated in newer LangChain versions)
- HumanMessage / AIMessage to structure the conversation
"""

import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

# Load API key from .env file
load_dotenv()


def create_chat_engine():
    """
    Creates the LLM model and an empty conversation history list.

    Returns:
        tuple: (llm, chat_history)
          - llm          : the Gemini model object
          - chat_history : list of messages (starts empty)
    """

    # Initialize the Gemini model
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.0-flash",
        google_api_key=os.getenv("GOOGLE_API_KEY"),
        temperature=0.7,
    )

    # Start with a system message that sets the assistant's personality
    chat_history = [
        SystemMessage(content=(
            "You are a helpful, friendly AI Query Assistant. "
            "Answer questions clearly and concisely. "
            "You remember everything said in this conversation."
        ))
    ]

    return llm, chat_history


def get_response(llm, chat_history, user_message):
    """
    Sends the user message + full history to Gemini and returns the reply.

    How memory works:
      1. We append the user's message to chat_history
      2. We send the ENTIRE chat_history to the LLM
      3. The LLM sees all previous messages — this IS the memory
      4. We append the AI's reply to chat_history for next time

    Args:
        llm          : the Gemini model object
        chat_history : list of previous messages
        user_message : string — what the user just typed

    Returns:
        string — the AI's reply
    """

    # Step 1: Add user message to history
    chat_history.append(HumanMessage(content=user_message))

    # Step 2: Send full history to Gemini and get response
    response = llm.invoke(chat_history)

    # Step 3: Add AI reply to history (so next turn remembers it)
    chat_history.append(AIMessage(content=response.content))

    return response.content