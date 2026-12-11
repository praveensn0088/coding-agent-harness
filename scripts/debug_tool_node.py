
from langchain_core.messages import AIMessage
from langchain_core.tools import tool
from langgraph.prebuilt import ToolNode


@tool
def add_numbers(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b


tool_node = ToolNode([add_numbers])

import inspect

print("\n--- ToolNode Diagnostics ---")
print("Object type:", type(tool_node))
print("Object module:", type(tool_node).__module__)
print("Object name:", getattr(tool_node, "name", None))
print("Object function:", getattr(tool_node, "func", None))
print("Function signature:",
      inspect.signature(tool_node.func)
      if getattr(tool_node, "func", None) else "No function")
print("Function accepts:", getattr(tool_node, "func_accepts", None))
print("Tool signatures:", inspect.signature(add_numbers))
print("--- End Diagnostics ---\n")

message = AIMessage(
    content="",
    tool_calls=[
        {
            "name": "add_numbers",
            "args": {"a": 10, "b": 20},
            "id": "call_123",
            "type": "tool_call",
        }
    ],
)

print("Registered tools:", list(tool_node.tools_by_name.keys()))
print("Input message:", message)

result = tool_node.invoke({"messages": [message]})

print("Tool execution result:", result)
