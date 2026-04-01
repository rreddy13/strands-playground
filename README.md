# Strands Ollama Playground

A beginner-friendly project to learn how AI agents work by building one from scratch using Ollama.

## Project Structure

```
strands-ollama-playground/
├── app.py                  # Entry point (CLI app)
├── agents/
│   ├── __init__.py
│   ├── base_agent.py       # Core agent logic
│   └── reasoning.py        # Decision making (LLM thinking)
├── tools/
│   ├── __init__.py
│   ├── calculator.py       # Example tool
│   └── file_tool.py        # (future)
├── llm/
│   ├── __init__.py
│   └── ollama_client.py    # Ollama wrapper
├── memory/
│   ├── __init__.py
│   └── simple_memory.py    # Conversation history
├── config/
│   └── settings.py         # Configs (model, params)
├── tests/                  # (optional but pro-level)
├── .env
├── requirements.txt
└── README.md
```

## Getting Started

1. Install Ollama: https://ollama.com
2. Pull a model: `ollama pull llama3`
3. Install dependencies: `pip install -r requirements.txt`
4. Run the app: `python app.py`

## Learning Path

1. Start with `llm/ollama_client.py` - get the LLM talking
2. Build `memory/simple_memory.py` - give it memory
3. Wire it up in `agents/base_agent.py` - create the agent loop
4. Add `tools/calculator.py` - teach it to use tools
5. Implement `agents/reasoning.py` - make it decide when to use tools
6. Bring it all together in `app.py`
