from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from studybuddy.templates import EXPLAIN_TEMPLATE, STUDY_TEMPLATE
from llm import llm


# Chain 1: Explain Chain
explain_prompt = ChatPromptTemplate.from_template(
    EXPLAIN_TEMPLATE
)

explain_chain = explain_prompt | llm | StrOutputParser()


# Chain 2: Study Chain
study_prompt = ChatPromptTemplate.from_template(
    STUDY_TEMPLATE
)

from langchain_core.runnables import RunnablePassthrough

study_chain = (
    RunnablePassthrough.assign(
        explanation=explain_chain
    )
    | study_prompt
    | llm
    | StrOutputParser()
)