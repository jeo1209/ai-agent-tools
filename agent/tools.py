from langchain.tools import tool
from ddgs import DDGS
import math
import os


@tool
def web_search(query: str) -> str:
    """Search the web for current information using DuckDuckGo."""
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=3))
        if not results:
            return "No results found."
        output = ""
        for r in results:
            output += f"Title: {r['title']}\nSummary: {r['body']}\nURL: {r['href']}\n\n"
        return output.strip()
    except Exception as e:
        return f"Search error: {str(e)}"


@tool
def calculator(expression: str) -> str:
    """Evaluate a mathematical expression safely."""
    try:
        allowed = {k: getattr(math, k) for k in dir(math) if not k.startswith("_")}
        result = eval(expression, {"__builtins__": {}}, allowed)
        return f"Result: {result}"
    except Exception as e:
        return f"Calculation error: {str(e)}"


@tool
def file_reader(filepath: str) -> str:
    """Read and return the content of a text file."""
    try:
        if not os.path.exists(filepath):
            return f"File not found: {filepath}"
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
        if len(content) > 2000:
            content = content[:2000] + "\n... [truncated]"
        return content
    except Exception as e:
        return f"File read error: {str(e)}"