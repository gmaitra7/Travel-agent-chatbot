# Travel Agent Chatbot using LangChain

## Objective

This project is a simple AI-powered Travel Agent Chatbot built using LangChain and OpenAI-compatible LLMs.

The chatbot:
- Answers ONLY travel-related questions
- Rejects non-travel questions
- Streams responses token-by-token
- Maintains chat memory manually using a Python List
- Summarizes chat history after every 5 conversations

---

# Features

## Travel-Only Assistant
The chatbot responds to:
- Flights
- Hotels
- Tourist destinations
- Vacations
- Travel planning
- Travel tips

For non-travel questions, it responds exactly with:

```text
I can’t help with it.