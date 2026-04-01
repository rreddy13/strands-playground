"""
Ollama Client
=============
Wrapper around the Ollama API for making LLM calls.

Students: Implement a client that:
- Connects to a local Ollama instance (default: http://localhost:11434)
- Sends chat messages and returns responses
- Handles errors gracefully

Docs: https://github.com/ollama/ollama/blob/main/docs/api.md
"""

import requests


class OllamaClient:
    def __init__(self, base_url: str = "http://localhost:11434", model: str = "llama3"):
        self.base_url = base_url
        self.model = model

    def chat(self, messages: list) -> str:
        """Send messages to Ollama and return the assistant's response."""
        # TODO: POST to /api/chat with {"model": ..., "messages": ...}
        # TODO: Parse and return the response content
        raise NotImplementedError("Students: Implement the Ollama chat call")

    def is_available(self) -> bool:
        """Check if the Ollama server is running."""
        # TODO: Try hitting the base_url and return True/False
        raise NotImplementedError("Students: Implement availability check")
