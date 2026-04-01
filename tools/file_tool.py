"""
File Tool (Future)
==================
A tool for reading/writing files - to be implemented later.

Students: This is a placeholder for a future tool.
Think about what file operations an agent might need.
"""


def read_file(filepath: str) -> str:
    """Read and return the contents of a file."""
    # TODO: Implement file reading with error handling
    raise NotImplementedError("Students: Implement file reading")


def write_file(filepath: str, content: str) -> str:
    """Write content to a file."""
    # TODO: Implement file writing with error handling
    raise NotImplementedError("Students: Implement file writing")


TOOL_DEFINITION = {
    "name": "file_tool",
    "description": "Read or write files on disk.",
    "parameters": {
        "filepath": "Path to the file",
        "content": "(For write) Content to write",
    },
}
