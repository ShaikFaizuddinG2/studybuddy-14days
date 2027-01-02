# Day 13 – StudyBuddy AI Agent with Tools & Memory

## 🎯 Objective

Build an AI Agent workflow in n8n that can automatically select tools, remember previous conversations, and assist students with learning and research.

## 🧱 Project: StudyBuddy v0.3

Created an AI-powered learning assistant using n8n.

### Workflow Components

1. **Chat Trigger** – Receives user messages through n8n built-in chat.
2. **AI Agent** – Understands requests and decides which tools to use.
3. **Groq Chat Model** – Powers the AI Agent's responses.
4. **Simple Memory** – Maintains conversation context with a context window length of 5.
5. **Wikipedia Tool** – Retrieves factual information and research.
6. **Calculator Tool** – Performs mathematical calculations.

### Workflow Architecture

```text
Chat Trigger
     |
     v
  AI Agent
     |
     |---- Groq Chat Model
     |
     |---- Simple Memory (Window: 5)
     |
     |---- Wikipedia
     |
     |---- Calculator
```

## 🤖 StudyBuddy Persona

Customised the AI Agent System Message with the following instructions:

- Friendly and supportive communication.
- Simple and concise explanations.
- Automatic tool selection.
- Memory-based conversation handling.
- Wikipedia for factual research.
- Calculator for mathematical operations.
- Ends responses with a check-your-understanding question.

## 🧪 Testing

Tested the AI Agent using n8n's built-in chat.

### Test 1: Conversation Memory

**Prompt:**
"I'm studying Artificial Intelligence and Machine Learning."

**Expected:** StudyBuddy remembers the subject.

### Test 2: Wikipedia Tool

**Prompt:**
"Who developed the theory of relativity?"

**Expected:** StudyBuddy uses Wikipedia to retrieve factual information.

### Test 3: Calculator Tool

**Prompt:**
"Calculate 456 × 789."

**Expected:** StudyBuddy uses Calculator.

**Result:** 359,784.

### Test 4: Memory Recall

**Prompt:**
"What subject did I tell you I was studying?"

**Expected:** StudyBuddy recalls Artificial Intelligence and Machine Learning from the earlier conversation.

### Combined Tool Test

**Prompt:**

"I'm studying Artificial Intelligence and Machine Learning.

First, use Wikipedia to research Albert Einstein and explain his contribution to science.

Next, use the Calculator to calculate 456 × 789 and 25% of 8,000.

Finally, remember that I'm studying Artificial Intelligence and Machine Learning because I'll ask you about it later.

Explain everything briefly and clearly."

**Expected tool usage:**
- Wikipedia for research.
- Calculator for mathematical calculations.
- Simple Memory for conversation context.

Execution logs were used to inspect tool activity.

## 📚 Key Learnings

- Understanding how AI Agents work in n8n.
- Connecting LLMs with external tools.
- Implementing conversational memory.
- Automatic tool selection based on user requests.
- Customising AI Agent behaviour through System Messages.
- Inspecting workflow execution logs.

## ⚖️ Fixed Workflow vs AI Agent

**My learning:** Use fixed workflows when the steps are predictable and predefined. Use AI Agents when dynamic decisions, reasoning and automatic tool selection are required.

## 🚀 Outcome

Developed StudyBuddy v0.3, an AI learning assistant combining Groq, Simple Memory, Wikipedia and Calculator through an n8n AI Agent workflow.

**Day 13 Completed!**