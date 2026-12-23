
from llm_config import llm
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda

# ==========================================
# PROMPT 1: GENERATE LEARNING ROADMAP
# ==========================================

roadmap_prompt = PromptTemplate.from_template(
    """
    Create a beginner-friendly learning roadmap
    for {topic}.

    Include 5 important topics in learning order.
    Keep the roadmap concise.
    """
)

roadmap_chain = (
    roadmap_prompt
    | llm
    | StrOutputParser()
)

# ==========================================
# PROMPT 2: EXPLAIN THE ROADMAP
# ==========================================

explanation_prompt = PromptTemplate.from_template(
    """
    You are an experienced programming instructor.

    Explain the following learning roadmap:

    {roadmap}

    For each topic, provide:
    1. What it means
    2. Why it is important
    3. A practical example
    """
)

explanation_chain = (
    explanation_prompt
    | llm
    | StrOutputParser()
)

# ==========================================
# CONNECT BOTH PROMPT CHAINS
# ==========================================

complete_chain = (
    roadmap_chain
    | RunnableLambda(
        lambda roadmap: {"roadmap": roadmap}
    )
    | explanation_chain
)

# ==========================================
# EXECUTE THE COMPLETE WORKFLOW
# ==========================================

result = complete_chain.invoke({
    "topic": "Python Programming"
})

print("\n===== FINAL LEARNING ROADMAP =====")
print(result)
