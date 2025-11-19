from utils.settings import azure_llm
from crewai import Agent, Task


mmd_builder = Agent(
    name="MermaidCodeAgent",
    role="Generate Mermaid diagram code from structured JSON data.",
    goal=(
        "Transform extracted JSON nodes and relationships into clean, valid "
        "Mermaid syntax (graph TD) for flowchart visualization."
    ),
    backstory=(
        "An expert diagram code generator specializing in converting structured data "
        "into precise Mermaid.js flowchart syntax. Skilled in ensuring syntax validity, "
        "hierarchical clarity, and readability for rendering in Draw.io or Markdown."
    ),
    llm=azure_llm,
    verbose=True,
)

mmd_builder_task = Task(
    description=(
        "Take the structured JSON output from the ExtractionAgent and generate a valid "
        "Mermaid flowchart code (graph TD). The diagram should represent the flow of nodes "
        "and relationships clearly."
    ),
    expected_output=(
        "A valid Mermaid code block starting with 'graph TD' that can be rendered directly "
        "in a Mermaid-compatible viewer."
    ),
    agent=mmd_builder,
    output_file="data/generated_flowchart.mmd",
)