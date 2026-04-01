"""
Calculator Tool Demo
====================
Demonstrates how to use Strands tools with an Ollama-powered agent.
Students: Try adding more tools or changing the prompts.
"""

from strands import Agent
from strands.models.ollama import OllamaModel
from strands_tools import calculator, current_time

# Create an Ollama model
ollama_model = OllamaModel(
    host="http://localhost:11434",
    model_id="llama3.1"
)

# System prompt keeps the agent focused and concise
SYSTEM_PROMPT = """You are a helpful math assistant. 
When asked a math question, use the calculator tool to compute the answer.
Be concise — only return the result and a brief explanation."""

# Create an agent with tools and a system prompt
agent = Agent(
    model=ollama_model,
    system_prompt=SYSTEM_PROMPT,
    tools=[calculator, current_time]
)

# --- Example 1: Basic calculation ---
print("=== Basic Calculation ===")
result = agent("What is the square root of 144?")
print(f"\nResult: {result.message}\n")

# --- Example 2: Multi-step math ---
print("=== Multi-step Math ===")
result = agent("What is (25 * 4) + (100 / 5)?")
print(f"\nResult: {result.message}\n")

# --- Example 3: Using current_time tool ---
print("=== Current Time ===")
result = agent("What is the current time?")
print(f"\nResult: {result.message}\n")
