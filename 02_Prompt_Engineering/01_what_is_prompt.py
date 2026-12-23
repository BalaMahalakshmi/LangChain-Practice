
from llm_config import llm
from langchain_core.messages import HumanMessage, SystemMessage

# System instruction
system_message = SystemMessage(
    content="You are an experienced AI/ML instructor. "
            "Explain concepts in beginner-friendly language."
)

# User prompt
human_message = HumanMessage(
    content="What is Machine Learning? "
            "Explain with a real-world example."
)

# Send messages to LLM
response = llm.invoke([
    system_message,
    human_message
])

print("\n===== LLM RESPONSE =====\n")
print(response.content)
