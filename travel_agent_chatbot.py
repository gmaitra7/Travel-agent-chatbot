# travel_agent_chatbot.py

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import HumanMessage, AIMessage
import os

# ==========================================
# API KEY
# ==========================================

os.environ["OPENAI_API_KEY"] = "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"


# ==========================================
# LLM SETUP
# ==========================================

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0,
    streaming=True
)

# ==========================================
# MEMORY
# ==========================================

# Store all conversation messages
chat_history = []

# Track total conversations
conversation_count = 0


# ==========================================
# PROMPT TEMPLATE
# ==========================================

travel_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
You are a Travel Agent Chatbot.

Rules:
1. Answer ONLY travel-related questions.
2. Travel topics include:
   - flights
   - hotels
   - destinations
   - tourism
   - trips
   - travel planning
   - vacation
   - travel tips
3. If the question is NOT travel-related,
   respond EXACTLY with:
   'I can’t help with it.'
4. Keep responses short and helpful.
"""
    ),
    ("human", "{user_input}")
])


# ==========================================
# SUMMARIZATION FUNCTION
# ==========================================

def summarize_chat(history):

    print("\n--- Summarizing Chat History ---")

    conversation_text = ""

    for message in history:

        if isinstance(message, HumanMessage):
            conversation_text += f"User: {message.content}\n"

        elif isinstance(message, AIMessage):
            conversation_text += f"Assistant: {message.content}\n"

    summary_prompt = f"""
Summarize the following conversation briefly.

Conversation:
{conversation_text}
"""

    response = llm.invoke(summary_prompt)

    summary = response.content

    print("Summary Saved.\n")

    return summary


# ==========================================
# STREAMING FUNCTION
# ==========================================

def stream_response(stream):

    full_response = ""

    for chunk in stream:

        if chunk.content:
            print(chunk.content, end="", flush=True)
            full_response += chunk.content

    return full_response


# ==========================================
# MAIN CHATBOT
# ==========================================

def start_chat():

    global conversation_count
    global chat_history

    print("=" * 50)
    print("Travel Agent Chatbot")
    print("Type 'exit' to quit")
    print("=" * 50)

    while True:

        user_input = input("\nYou: ")

        # Exit condition
        if user_input.lower() == "exit":
            print("\nGoodbye!")
            break

        # Save user message
        chat_history.append(
            HumanMessage(content=user_input)
        )

        # Create prompt
        formatted_prompt = travel_prompt.format_messages(
            user_input=user_input
        )

        # Stream response
        print("\nBot: ", end="", flush=True)

        response_stream = llm.stream(formatted_prompt)

        final_response = stream_response(response_stream)

        print("\n")

        # Save AI response
        chat_history.append(
            AIMessage(content=final_response)
        )

        # Increase conversation count
        conversation_count += 1

        # ======================================
        # SUMMARIZE AFTER EVERY 5 CONVERSATIONS
        # ======================================

        if conversation_count % 5 == 0:

            summary = summarize_chat(chat_history)

            # Replace old history with summary
            chat_history = [
                AIMessage(
                    content=f"Previous Conversation Summary: {summary}"
                )
            ]


# ==========================================
# RUN APPLICATION
# ==========================================

if __name__ == "__main__":
    start_chat()