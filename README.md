# StudyBuddy – 14 Days of AI Agents 🚀

StudyBuddy is an AI-powered learning assistant designed to help students understand topics, summarize study materials, generate practice questions, and improve their learning experience.

Through this 14-day challenge, I will gradually explore AI Agents, understand how they work, and build the foundation for an intelligent study assistant.

## 🎯 Project Goal

To develop an AI-powered assistant that makes learning easier, smarter, and more effective for students.

## 📅 Challenge Progress

- **Day 1:** AI Agent Fundamentals and Project Setup
- **Day 2:** Exploring LLMs, Prompt Engineering and System Messages
- **Day 3:** Comparing LLM Models – Groq Large, Groq Small and Ollama; integrating multiple LLM providers.
- **Day 4:** LangChain Chains and Workflows using LCEL.
- **Day 5:** Structured Output Generation – Flashcards and Multiple-Choice Quiz Generation using Pydantic.

## 🛠️ Technologies Explored

- Python
- LangChain
- Google Gemini
- Groq API
- Ollama
- Llama 3.2
- Pydantic
- Git and GitHub
- Python-dotenv

## 🤖 LLM Providers

StudyBuddy currently supports three LLM providers:

1. **Google Gemini** – Cloud-based AI model.
2. **Groq** – Fast LLM inference using GPT-OSS models.
3. **Ollama** – Local LLM execution using Llama 3.2.

The provider can be switched using the `LLM_PROVIDER` environment variable.

## 📊 Day 3 – Model Comparison

| Model | Average Quality | Average Response Time |
|---|---:|---:|
| Groq Large (GPT-OSS 120B) | 4.83/5 | 1.16 sec |
| Groq Small (GPT-OSS 20B) | 4.67/5 | 0.89 sec |
| Ollama (Llama 3.2) | 3.83/5 | 36.33 sec |

*Results are based on our experimental tests using three different system prompts.*

## 🔗 Day 4 – Chains and Workflows

Explored LangChain Chains and LangChain Expression Language (LCEL).

- Created `explain_chain` to explain topics at a selected learning level.
- Created `study_chain` to convert explanations into three revision points.
- Used `ChatPromptTemplate` to separate prompts from chain logic.
- Implemented two-step workflows using `RunnablePassthrough.assign()`.
- Tested individual inputs using `.invoke()`.
- Executed multiple topics using `.batch()`.

## 🧠 Day 5 – Structured Output: Flashcards and Quiz Generation

Explored structured output generation using LangChain and Pydantic.

- Created Pydantic schemas for flashcards and quiz questions.
- Implemented `make_flashcards()` to generate exactly five topic-based flashcards.
- Implemented `make_quiz()` to generate exactly three multiple-choice questions.
- Generated four options for each quiz question.
- Used `correct_index` to identify the correct answer.
- Integrated structured output using `llm.with_structured_output()`.
- Added validation for quiz question count, options, and correct answer indices.
- Tested the generation pipeline with different topics.

## 📂 Project Structure

```text
studybuddy-14days/
│
├── daily/
│   ├── data/
│   ├── day01.md
│   ├── day02.md
│   └── day03.md
│
├── studybuddy/
│   ├── schemas.py
│   ├── templates.py
│   └── chains.py
│
├── llm.py
├── groq_test.py
├── test_day05.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## 🚀 Current Progress

The initial foundation of StudyBuddy is being developed through hands-on experiments with different LLMs, prompt engineering, multi-provider integration, LangChain chains and workflows, and structured AI output generation.

The project currently supports topic explanations, revision points, flashcard generation, and multiple-choice quiz generation.

More features and improvements will be added throughout the 14-day challenge.

---

**Challenge:** 14 Days of AI Agents  
**Learning Platforms:** IDC and Codebasics
