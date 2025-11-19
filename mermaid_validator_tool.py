from crewai.tools import BaseTool

class MermaidValidatorTool(BaseTool):
    name:str = "Mermaid Validator"
    description:str = ("Validate and clean mermaid (.mmd) text or file by removing extra lines." 
                           "qoutes and redundant text such as 'mermaid code' or "
                           " '```' at the end or start of code"
    )

    def _run(self, text: str) -> str:
        """
         cleans up the raw mermaid code text
        :param text:
        :return:
        """
        try:
            #strip whitespace and blank lines from start and end
            cleaned = text.strip()
            #Remove triple goutes if present
            if cleaned.startswith("```") or cleaned.startswith("```"):
                cleaned = cleaned [3:]
            if cleaned.endswith("```") or cleaned.endswith("```"):
                cleaned = cleaned[:-3]
            cleaned = cleaned.replace("mermaid code", "")
            cleaned = cleaned.replace("Mermaid Code", "")
            cleaned = cleaned.replace("mermaid", "")
            cleaned = cleaned.replace("","")
            cleaned = cleaned.strip()
            return cleaned
        except Exception as e:
            return f"Error cleaning MMD text:{e}"