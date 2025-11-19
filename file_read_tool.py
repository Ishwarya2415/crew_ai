from crewai.tools import BaseTool
from docling.document_converter import DocumentConverter


class FileReaderTool(BaseTool):
    name: str = "File_Reader"
    description: str = (
    "Reads a PDF file and returns the extracted text as a single string."
    "Useful for giving document to an agent."
    )
    def _run(self, file_path: str)-> str:
        """
        Extract text from a pdf file.
        :param file_path: str: Path of the file to read
        :return: str: Extracted text content"""

        converter = DocumentConverter()

        try:
            result = converter.convert(file_path)
            markdown_text = result.document.export_to_markdown()
            return markdown_text
        except Exception as e:
            return f"Error reading PDF {file_path}:{e}"