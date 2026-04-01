"""
Entry Point - CLI Application
=============================
This is the main entry point for the Strands Ollama Agent.
Students: Build your CLI interaction loop here.

Hints:
- Import your agent from agents/
- Import your LLM client from llm/
- Create a simple input loop to chat with the agent
"""


def main():
    # TODO: Initialize the Ollama client
    # TODO: Initialize the agent
    # TODO: Start the conversation loop
    print("Welcome to Strands Ollama Playground!")
    print("Type 'quit' to exit.\n")

    while True:
        user_input = input("You: ")
        if user_input.lower() in ("quit", "exit"):
            print("Goodbye!")
            break
        # TODO: Send user_input to the agent and print the response
        print(f"Agent: [Your agent response here]")


if __name__ == "__main__":
    main()
