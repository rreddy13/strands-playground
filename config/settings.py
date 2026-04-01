"""
Settings / Configuration
========================
Central place for all configuration values.

Students: Load settings from .env or define defaults here.
Tip: Use python-dotenv to load from .env file.
"""

import os

# Ollama settings
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3")

# Agent settings
MAX_MEMORY_MESSAGES = int(os.getenv("MAX_MEMORY_MESSAGES", "50"))
TEMPERATURE = float(os.getenv("TEMPERATURE", "0.7"))

# TODO: Add more settings as needed
