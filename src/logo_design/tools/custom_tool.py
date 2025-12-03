import os
from crewai.tools import BaseTool
from pydantic import Field
from dotenv import load_dotenv
import PyPDF2


load_dotenv()

# Read PDF content once at startup
def _load_pdf_content(pdf_path: str) -> str:
    """Load and extract text from PDF."""
    try:
        with open(pdf_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)
            text = ""
            for page in reader.pages:
                text += page.extract_text() + "\n"
            return text
    except Exception as e:
        return f"Error reading PDF: {str(e)}"

# Load the user profile content
company_information_content = _load_pdf_content("knowledge/PANAWA ent.pdf")


class CompanyInformationSearchTool(BaseTool):
    """Tool to search the company information PDF."""
    
    name: str = "Search Company Information"
    description: str = (
        "Search PANAWA's company information PDF for details. "
        "Use this to find company background, services, contact information, and organizational details. "
        "Input should be a search query string like 'company background', 'services' e.t.c. "
        "Returns the full company profile content."
    )
    
    def _run(self, query: str = "") -> str:
        """Return the full company information content for the agent to analyze."""
        # Handle dict input from LLM
        if isinstance(query, dict):
            query = str(query.get("query", query.get("description", "")))
        
        # Return the full profile - let the LLM do the filtering
        return f"Company Information Content:\n\n{company_information_content}"


# Create instance of the custom tool
company_information_tool = CompanyInformationSearchTool()
