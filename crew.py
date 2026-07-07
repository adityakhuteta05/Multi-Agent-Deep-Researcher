import os
from crewai import Crew, Process, LLM
from agents.search_agent import create_search_agent
from agents.analyst_agent import create_analyst_agent
from agents.writer_agent import create_writer_agent
from tasks.search_tasks import create_search_task
from tasks.analyze_tasks import create_analyze_task
from tasks.write_tasks import create_write_task

# Initialize the local LLM using CrewAI's native LLM class (which uses LiteLLM)
# Assuming ollama is running locally on the default port
# Replace 'deepseek-r1:7b' with the exact model name you pulled in Ollama
llm = LLM(
    model="ollama/deepseek-r1:1.5b",
    base_url="http://localhost:11434"
)

def kickoff_research(query: str) -> str:
    """
    Kicks off the research crew for a given query.
    """
    
    # Create agents
    search_agent = create_search_agent(llm)
    analyst_agent = create_analyst_agent(llm)
    writer_agent = create_writer_agent(llm)

    # Create tasks
    search_task = create_search_task(search_agent, query)
    analyze_task = create_analyze_task(analyst_agent, search_task)
    write_task = create_write_task(writer_agent, analyze_task)

    # Assemble crew
    crew = Crew(
        agents=[search_agent, analyst_agent, writer_agent],
        tasks=[search_task, analyze_task, write_task],
        process=Process.sequential,
        verbose=True
    )

    # Execute
    result = crew.kickoff()
    
    # Depending on CrewAI version, kickoff returns a CrewOutput object or a string.
    # Convert to string to be safe for MCP.
    return str(result)
