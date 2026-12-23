
from llm_config import llm

# =================================
# 1. STATIC PROMPT
# =================================

static_prompt = "Explain Artificial Intelligence."

static_response = llm.invoke(static_prompt)

print("\n===== STATIC PROMPT =====")
print(static_response.content)


# =================================
# 2. DYNAMIC PROMPT
# =================================

topic = input("\nEnter a topic: ")

dynamic_prompt = f"""
Explain {topic} in simple words.
Provide:
1. Definition
2. Real-world example
3. Applications
"""

dynamic_response = llm.invoke(dynamic_prompt)

print("\n===== DYNAMIC PROMPT =====")
print(dynamic_response.content)
