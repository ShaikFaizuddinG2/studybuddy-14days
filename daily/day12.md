# Day 12 – Introduction to n8n Workflows

## Objective
Explore workflow automation using n8n and build an AI-powered Wikipedia summarizer using a visual workflow.

## Project: StudyBuddy – AI Wikipedia Summarizer

Built an automated workflow that retrieves information from Wikipedia, processes it using an AI model, and generates three simple summary points.

## Workflow Architecture

Manual Trigger → HTTP Request → Edit Fields → Basic LLM Chain → Code in JavaScript

Groq Chat Model is connected to the Basic LLM Chain.

## Tools and Technologies
- n8n – Workflow automation
- Wikipedia REST API – Information retrieval
- Groq API – AI-powered summarization
- OpenAI GPT-OSS 20B – Language model
- JavaScript – Output processing

## Implementation

1. Manual Trigger starts the workflow.
2. HTTP Request retrieves the Artificial Intelligence article summary from Wikipedia.
3. Edit Fields extracts the article title and summary.
4. Basic LLM Chain sends the information to the Groq language model.
5. The AI generates three informative bullet points.
6. Code in JavaScript separates the generated points into individual output items.

## Result

Successfully executed the complete workflow.

- All workflow nodes executed successfully.
- Three separate summary items were generated.
- Each item contains a bullet number, summary point, and original AI response.

## What I Learned

- Understanding visual workflow automation with n8n.
- Connecting external APIs to automation workflows.
- Integrating Groq with an LLM chain.
- Processing AI-generated responses using JavaScript.
- Building AI-powered automation without writing the entire application manually.

## Conclusion

Successfully built and tested an AI-powered Wikipedia summarizer using n8n as part of the StudyBuddy 14-Day AI Agents Challenge.