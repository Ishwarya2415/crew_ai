from crewai import Crew
from agents.extraction_agent import extraction_agent, extract_task
from agents.mmdbuilder_agent import mmd_builder,mmd_builder_task
from agents.mmdvalidator_agent import validator_agent, validate_mmd
from tools.file_read_tool import FileReaderTool
import warnings
warnings.filterwarnings('ignore')

crew = Crew(
 agents = [extraction_agent,], #validator_agent
 tasks = [extract_task,mmd_builder_task] # validate_mmd
)
reader_Tool = FileReaderTool()

if __name__ == "__main__":
     path = r"CBM_Process Internal Order Settlement.docx"
     result = reader_Tool._run(file_path=path)
     print(result)
     # result = crew.kickoff(inputs={"file_path":path})
     # print(result)