# Day 5 – Structured Output Generation 🚀

## 🎯 Objective

Explore structured output generation using LangChain and Pydantic to generate flashcards and multiple-choice quizzes for StudyBuddy.

## 📚 Concepts Learned

- Understanding structured output in LLMs.
- Introduction to Pydantic and data validation.
- Creating structured data schemas using Pydantic models.
- Using `with_structured_output()` in LangChain.
- Generating consistent and predictable AI responses.
- Validating AI-generated quiz questions and answers.

## 🛠️ Implementation

### 1. Flashcard Generation

Created a flashcard generation chain that produces exactly five flashcards for a given topic.

Each flashcard contains:
- Question
- Answer

Implemented using the `Flashcard` and `FlashcardSet` Pydantic models.

### 2. Quiz Generation

Created a quiz generation chain that produces exactly three multiple-choice questions.

Each question contains:
- Question
- Four answer options
- Correct answer index

Implemented using the `QuizQuestion` and `QuizSet` Pydantic models.

### 3. Validation

Added validation to ensure:
- Exactly three quiz questions are generated.
- Each question contains exactly four options.
- The correct answer index is between 0 and 3.

## 💻 Technologies Used

- Python
- LangChain
- Google Gemini
- Pydantic

## 🧪 Testing

Tested the flashcard and quiz generation functions using different topics.

Verified that:
- Five flashcards are generated successfully.
- Three MCQs are generated successfully.
- Each MCQ contains four options.
- Correct answer indices are generated within the valid range.

## ✅ Outcome

Successfully implemented structured flashcard and quiz generation in StudyBuddy using LangChain and Pydantic.

This makes AI-generated learning materials more consistent, structured, and easier to process programmatically.

---

**Challenge:** 14 Days of AI Agents  
**Day:** 05  
**Learning Platforms:** IDC and Codebasics