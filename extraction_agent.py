from tools.file_read_tool import FileReaderTool
from utils.settings import azure_llm
from crewai import Agent, Task

pdf_tool = FileReaderTool()

extraction_agent = Agent(
    role="Knowledge Extraction Agent",
    goal="Extract nodes and relationships from a document for flowchart representation.",
    backstory="An expert in understanding document structure and identifying relationships.",
    tools=[pdf_tool],
    llm=azure_llm
)

extract_task = Task(
    description=(
        "Use the File_Reader Tool to read the provided file and extract key nodes "
        "and relationships. Output should be in JSON format."
    ),
    expected_output="A structured JSON with nodes and relationships.",
    agent=extraction_agent,
    output_file="data/structure.json"
)