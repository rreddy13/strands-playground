"""
Simple Memory
=============
Stores conversation history so the agent has context.

Students: Implement a memory class that:
- Stores messages as a list of {"role": ..., "content": ...}
- Supports adding new messages
- Returns the full conversation history
- (Bonus) Limits history to last N messages to manage context window
"""


class SimpleMemory:
    def __init__(self, max_messages: int = 50):
        self.max_messages = max_messages
        # TODO: Initialize the message store

    def add(self, role: str, content: str):
        """Add a message to memory. Role is 'user', 'assistant', or 'system'."""
        # TODO: Append the message and enforce max_messages limit
        raise NotImplementedError("Students: Implement add message")

    def get_history(self) -> list:
        """Return the full conversation history."""
        # TODO: Return the stored messages
        raise NotImplementedError("Students: Implement get history")

    def clear(self):
        """Clear all conversation history."""
        # TODO: Reset the message store
        raise NotImplementedError("Students: Implement clear")
