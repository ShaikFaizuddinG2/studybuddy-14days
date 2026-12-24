# Day 4 – Chains and Workflows

## Objective
Build reusable LangChain workflows using `explain_chain` and `study_chain` to explain topics and generate revision points.

## Concepts Learned

- Understanding LangChain Chains.
- Creating prompts using `ChatPromptTemplate`.
- Using LCEL (`|` operator) to connect components.
- Implementing two-step workflows.
- Using `.invoke()` for individual inputs.
- Using `.batch()` for multiple inputs.
- Understanding the difference between workflows and AI agents.

## Implementation

### 1. Explain Chain
Created an `explain_chain` that explains a given topic according to the selected learning level.

### 2. Study Chain
Created a `study_chain` that:
- Generates a topic explanation.
- Converts the explanation into exactly three revision points.

### 3. Batch Processing

Tested the workflow on three topics:

1. Artificial Intelligence
2. Deep Learning
3. Natural Language Processing

All three topics successfully generated revision points.

## Workflow

Topic + Learning Level
        |
        v
   Explain Chain
        |
        v
    Explanation
        |
        v
    Study Chain
        |
        v
 Three Revision Points

## Workflow vs Agent

A workflow follows predefined steps, whereas an AI agent can dynamically decide which actions or tools to use to accomplish a task.

## Outcome

Successfully implemented and tested two LangChain chains and executed the study workflow on three different topics using `.batch()`.

## Project
StudyBuddy – 14 Days of AI Agents