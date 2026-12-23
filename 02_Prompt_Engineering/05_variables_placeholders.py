
from llm_config import llm
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Create a template with multiple variables
prompt = PromptTemplate(
    input_variables=["topic", "language", "level"],
    template="""
    Explain {topic} in {language}.

    Target audience: {level}

    Include:
    1. Simple definition
    2. Example
    3. Practical applications
    """
)

# Create chain
chain = prompt | llm | StrOutputParser()

# Dynamic values
user_input = {
    "topic": "Artificial Intelligence",
    "language": "English",
    "level": "Beginner"
}

# Execute
response = chain.invoke(user_input)

print("\n===== VARIABLE PROMPT RESPONSE =====")
print(response)
