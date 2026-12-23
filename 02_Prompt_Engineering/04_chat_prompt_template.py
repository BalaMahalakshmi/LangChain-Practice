
from llm_config import llm
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Step 1: Create chat prompt
chat_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are an experienced {role}. "
        "Explain concepts in a beginner-friendly way."
    ),
    (
        "human",
        "Explain {topic} with a real-world example."
    )
])

# Step 2: Create chain
chain = chat_prompt | llm | StrOutputParser()

# Step 3: Execute
response = chain.invoke({
    "role": "AI/ML instructor",
    "topic": "Large Language Models"
})

print("\n===== CHAT PROMPT RESPONSE =====")
print(response)
