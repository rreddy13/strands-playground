"""
Base Agent
==========
Core agent logic that orchestrates LLM calls, tool usage, and memory.

Students: Implement the Agent class that:
- Accepts a user message
- Sends it to the LLM (via ollama_client)
- Decides if a tool should be called (via reasoning)
- Stores conversation in memory
- Returns the final response
"""


class Agent:
    def __init__(self, llm_client=None, memory=None, tools=None):
        # TODO: Store references to llm_client, memory, and tools
        pass

    def run(self, user_message: str) -> str:
        """Process a user message and return the agent's response."""
        # TODO: Add message to memory
        # TODO: Call the LLM with conversation history
        # TODO: Check if the LLM wants to use a tool
        # TODO: Return the final response
        raise NotImplementedError("Students: Implement the agent run loop")
