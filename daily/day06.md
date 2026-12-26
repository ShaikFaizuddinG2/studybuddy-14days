# Day 6 – Conversation History & Memory 🧠

## Overview
Today, I explored conversation history and memory management in LangChain. I learned how AI models maintain context by sending previous messages along with new user inputs.

## Concepts Learned

1. **Conversation History:** Maintaining previous user and AI messages.
2. **Message Types:** Understanding SystemMessage, HumanMessage, and AIMessage.
3. **Conversation Memory:** Allowing the LLM to refer to previous conversations.
4. **History Trimming:** Limiting stored messages to manage context and token usage.
5. **Memory Management:** Implementing functionality to clear conversation history.

## Implementation

Created the following:

- `test_day06.py` – Tested conversation history and memory.
- `studybuddy/chat.py` – Implemented a reusable chatbot class.
- Conversation history management.
- Automatic history trimming.
- Clear history functionality.

## Experiments

Tested whether StudyBuddy could remember personal details shared earlier in a conversation.

Also explored how trimming conversation history affects the chatbot's ability to recall older information.

## Key Learning

LLMs do not automatically remember previous conversations. Previous messages must be included in the request to maintain conversational context.

History trimming helps control token usage but can remove important older information.

## Outcome

Successfully implemented a reusable chatbot with conversation history, automatic history trimming, and memory-clearing functionality.

**Day 6 Completed! 🚀**