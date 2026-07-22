from mcp.server.fastmcp import FastMCP

# Create the server — the name identifies it to clients
mcp = FastMCP("demo-tools")

@mcp.tool()
def calculator(expression: str) -> str:
    """Evaluate a math expression. E.g. '20 * 0.15' or '99/12'."""
    try:
        import math
        allowed = {k: v for k,v in math.__dict__.items() if not k.startswith('_')}
        allowed.update({"abs": abs, "round": round})
        result = eval(expression, {"__builtins__": {}}, allowed)
        return f"Result: {result}"
    except Exception as e:
        return f"Calculator Error: {e}"
    
@mcp.tool()
def word_count(text: str) -> str:
    """Count the number of word in a text."""
    count = len(text.split())
    return f"Word count: {count}"

if __name__ == "__main__":
    mcp.run() # defaults to stdio transport