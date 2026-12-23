
from llm_config import llm
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Step 1: Create PromptTemplate
prompt = PromptTemplate.from_template(
    """
    You are an AI/ML instructor.

    Explain {topic} for a beginner.

    Include:
    1. Definition
    2. How it works
    3. Real-world example
    4. Applications
    """
)

# Step 2: Provide dynamic input
formatted_prompt = prompt.format(
    topic="Neural Networks"
)

print("\n===== FORMATTED PROMPT =====")
print(formatted_prompt)

# Step 3: Create LangChain pipeline
chain = prompt | llm | StrOutputParser()

# Step 4: Execute chain
response = chain.invoke({
    "topic": "Neural Networks"
})

print("\n===== LLM RESPONSE =====")
print(response)
