from mcp.server.fastmcp import FastMCP
from mcp.server.transport_security import TransportSecuritySettings

mcp = FastMCP(
    "Math-Server",
    transport_security=TransportSecuritySettings(
        enable_dns_rebinding_protection=True,
        allowed_hosts=[
            "127.0.0.1:8080",
            "localhost:8080",
            "harsh-calculator-mcp-server.fastmcp.app",
            "harsh-calculator-mcp-server.fastmcp.app:*"
        ]
    )
)


# 1. Addition
@mcp.tool()
def addition(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


# 2. Subtraction
@mcp.tool()
def subtraction(a: float, b: float) -> float:
    """Subtract two numbers."""
    return a - b


# 3. Multiplication
@mcp.tool()
def multiplication(a: float, b: float) -> float:
    """Multiply two numbers."""
    return a * b


# 4. Division
@mcp.tool()
def division(a: float, b: float) -> float:
    """Divide two numbers."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


# 5. Modulus
@mcp.tool()
def modulus(a: int, b: int) -> int:
    """Calculate the remainder of two numbers."""
    if b == 0:
        raise ValueError("Cannot calculate modulus with zero")
    return a % b


# 6. Percentage
@mcp.tool()
def percentage(obtained_marks: float, total_marks: float) -> float:
    """Calculate percentage using obtained marks and total marks."""
    if total_marks == 0:
        raise ValueError("Total marks cannot be zero")
    return (obtained_marks / total_marks) * 100


# Run MCP Server
if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)
