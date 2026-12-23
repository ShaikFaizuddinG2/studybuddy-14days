# Day 3 – Comparing LLM Models

## Objective
Compare Large Groq, Small Groq and Ollama models based on response quality and generation time.

## Models Tested

1. Groq Large – openai/gpt-oss-120b
2. Groq Small – openai/gpt-oss-20b
3. Ollama Local – llama3.2 (3.2B)

## Prompts Used

1. Patient Teacher
2. Strict Examiner
3. Cricket Friend

Question: Explain Artificial Intelligence with an example.

## Experimental Results

| Model | Patient Teacher | Strict Examiner | Cricket Friend | Average Quality | Average Time |
|---|---:|---:|---:|---:|---:|
| Groq Large | 5/5 | 5/5 | 4.5/5 | 4.83/5 | 1.16 sec |
| Groq Small | 4.5/5 | 5/5 | 4.5/5 | 4.67/5 | 0.89 sec |
| Ollama Llama 3.2 | 4/5 | 3.5/5 | 4/5 | 3.83/5 | 36.33 sec |

## Key Observations

- Groq Large delivered the highest average quality.
- Groq Small delivered the fastest average response.
- Ollama demonstrated local model execution without relying on a cloud API.
- Different system prompts influenced response style and answer quality.

## Provider Integration

Updated llm.py to support three LLM providers:

Gemini – Google Gemini API

Groq – GPT-OSS 120B

Ollama – Llama 3.2 (local model)

The provider can be selected by changing the LLM_PROVIDER variable in the .env file.

## Conclusion

The experiment demonstrated how different LLM providers and model sizes affect response time and answer quality. Groq models delivered faster responses in our tests, while Ollama provided a local execution option.

This comparison will help in selecting suitable models for the StudyBuddy project.
