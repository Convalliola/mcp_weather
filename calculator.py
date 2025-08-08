from typing import Any
import httpx
from mcp.server.fastmcp import FastMCP
from typing import Literal

mcp = FastMCP("calculator")

@mcp.tool()
def simple_math(a: float, b: float, operation: Literal["add", "subtract", "multiply", "divide"]) -> float:
    """Выполняет простые математические операции

    Args:
        a: Первое число
        b: Второе число
        operation: Операции сложения(add), вычитания(subtract), умножения(multiply) и деления(divide)
    """
    if operation == "add":
        return a + b
    elif operation == "subtract":
        return a - b
    elif operation == "multiply":
        return a * b
    elif operation == "divide":
        return a / b
    return "Неизвестная операция"

if __name__ == "__main__":
    mcp.run()