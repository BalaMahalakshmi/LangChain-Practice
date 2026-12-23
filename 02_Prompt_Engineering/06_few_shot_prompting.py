
from llm_config import llm
from langchain_core.prompts import (
    FewShotPromptTemplate,
    PromptTemplate
)
from langchain_core.output_parsers import StrOutputParser

# Step 1: Prepare examples
examples = [
    {
        "review": "This product is amazing!",
        "sentiment": "Positive"
    },
    {
        "review": "I hate this product.",
        "sentiment": "Negative"
    },
    {
        "review": "The product is okay.",
        "sentiment": "Neutral"
    }
]

# Step 2: Define example format
example_prompt = PromptTemplate.from_template(
    """
    Review: {review}
    Sentiment: {sentiment}
    """
)

# Step 3: Create FewShotPromptTemplate
few_shot_prompt = FewShotPromptTemplate(
    examples=examples,
    example_prompt=example_prompt,
    prefix="""
    You are a sentiment classification AI.

    Classify customer reviews into:
    Positive, Negative, or Neutral.

    Follow the examples below.
    """,
    suffix="""
    Review: {input}
    Sentiment:
    """,
    input_variables=["input"]
)

# Step 4: Create chain
chain = few_shot_prompt | llm | StrOutputParser()

# Step 5: Test with new input
response = chain.invoke({
    "input": "I am not satisfied with this product."
})

print("\n===== FEW-SHOT RESPONSE =====")
print(response)
