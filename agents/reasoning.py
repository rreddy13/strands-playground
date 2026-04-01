"""
Reasoning Module
================
Decision-making logic - how the agent "thinks" and decides what to do.

Students: Implement functions that:
- Parse LLM output to detect tool calls
- Decide whether to call a tool or respond directly
- Handle multi-step reasoning (ReAct pattern)
"""


def should_use_tool(llm_response: str) -> bool:
    """Determine if the LLM response indicates a tool should be used."""
    # TODO: Parse the LLM response for tool-call indicators
    raise NotImplementedError("Students: Implement tool detection logic")


def extract_tool_call(llm_response: str) -> dict:
    """Extract tool name and arguments from the LLM response."""
    # TODO: Parse and return {"tool": "...", "args": {...}}
    raise NotImplementedError("Students: Implement tool call extraction")
