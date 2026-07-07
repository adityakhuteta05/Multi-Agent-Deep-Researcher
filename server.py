from mcp.server.fastmcp import FastMCP
from crew import kickoff_research
from dotenv import load_dotenv
import os
import sys

# Load environment variables from .env file
load_dotenv()

# Ensure SERPER_API_KEY is present
if not os.environ.get("SERPER_API_KEY"):
    print("Warning: SERPER_API_KEY environment variable is not set. The search agent will fail.", file=sys.stderr)

# Create the FastMCP server
mcp = FastMCP("crew_research")

@mcp.tool()
def crew_research(query: str) -> str:
    """
    Executes a multi-agent deep research workflow on a given query.
    This will use web search, analyze the facts, deduplicate them, and return a comprehensive markdown report with citations.
    
    Args:
        query: The topic or question to research.
        
    Returns:
        A markdown-formatted string containing the final research report.
    """
    try:
        return kickoff_research(query)
    except Exception as e:
        return f"An error occurred during research: {str(e)}"

if __name__ == "__main__":
    mcp.run(transport="stdio")
