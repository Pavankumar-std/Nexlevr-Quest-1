
import json
from pathlib import Path

from smolagents import CodeAgent, LiteLLMModel, tool

# 1. Connect to our local Qwen model
model = LiteLLMModel(
    model_id="ollama_chat/qwen2.5:7b",
    api_base="http://127.0.0.1:11434",
    num_ctx=8192,
)

# 2. Create a tool to read product prices
@tool
def lookup_product_price(product_name: str) -> str:
    """
    Look up a product's price and stock status
    from the local products.json file.

    Args:
        product_name: Name of the product to look up.
    """
    file_path = Path(__file__).parent / "products.json"

    with open(file_path, "r", encoding="utf-8") as file:
        products = json.load(file)

    product = products.get(product_name.lower())

    if product is None:
        return f"Product '{product_name}' was not found."

    return (
        f"Product: {product_name}\n"
        f"Price: {product['currency']} {product['price']}\n"
        f"Stock: {product['stock']}"
    )

# 3. Create the AI agent with one custom tool
agent = CodeAgent(
    tools=[lookup_product_price],
    model=model,
    max_steps=4,
)

# 4. Give the agent a task
response = agent.run(
    "Find the price and stock status of headphones. "
    "Use the lookup_product_price tool and explain the result."
)

# 5. Display the final answer
print("\n===== NEXLEVR QUEST 1 =====")
print(response)
