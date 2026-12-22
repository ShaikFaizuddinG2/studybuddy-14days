# Day 2 – Set Up and Make Your First LLM Call

## Objective
Learn how to connect an LLM using LangChain and understand system messages and model parameters.

## Tasks Completed

1. Created a Python virtual environment.
2. Installed LangChain and required dependencies.
3. Generated and configured a Gemini API key.
4. Created the first LLM call using LangChain.
5. Explored SystemMessage and HumanMessage.
6. Experimented with three different system personalities:
   - Patient Teacher
   - Strict Examiner
   - Cricket Lover

## Technologies Used
- Python
- LangChain
- Google Gemini API
- python-dotenv

## Key Learnings
- Understood how LangChain communicates with LLMs.
- Learned how system messages influence AI responses.
- Understood the importance of securely storing API keys using environment variables.
- Observed that model configurations and supported parameters depend on the selected model.

## Files Created
- llm.py
- system_message_experiment.py
- .env.example
- .gitignore
- requirements.txt

  ## Temperature Experiment

Attempted to compare temperature values 0 and 1.

However, the selected Gemini 3.5 Flash-Lite model uses fixed sampling defaults and ignores custom temperature values.

**Learning:** Model parameters depend on the capabilities and restrictions of the selected LLM. Not every model supports temperature customization.
