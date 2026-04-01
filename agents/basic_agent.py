from strands import Agent
from strands.models.ollama import OllamaModel
import logging

# Enable logging to see what's happening under the hood
logging.basicConfig(level=logging.INFO)

# Create an Ollama model instance
ollama_model = OllamaModel(
    host="http://localhost:11434",
    model_id="llama3.1",
    temperature=0.7,
    keep_alive="10m",
    stop_sequences=["###", "END"],
    options={"top_k": 40}
    

)

# Create the agent
agent = Agent(model=ollama_model)

# Call the agent and capture the result
#result = agent("Tell me about Strands agents.")
result= agent("Write a short 10 lines story about an AI assistant.")

# The result object has a message attribute with the response
print("\n--- Agent Response ---")
print(result.message)
