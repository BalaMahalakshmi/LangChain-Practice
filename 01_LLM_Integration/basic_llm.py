
import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
)

# Load environment variables
load_dotenv()

# Initialize the LLM
llm = ChatGroq(
    model=os.environ["GROQ_MODEL"],
    temperature=0
)

# Define messages
messages = [
    SystemMessage(
        content="You are an Career Guidance Assistant. so tell me the guidance in step by step. Explain concepts and roadmap clearly,"
        
    ),
    HumanMessage(
        content="I wants to learn the Python from the scratch. Can you please provide me the roadmap and guidance for learning Python?"
    )
]

# Send messages to the model
response = llm.invoke(messages)

# Display the response
print("\nAI Response:")
print(response.content)
