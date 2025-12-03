import os
from crewai_tools import TavilySearchTool, TavilyExtractorTool
from dotenv import load_dotenv

load_dotenv()

search_tool = TavilySearchTool()
extractor_tool = TavilyExtractorTool()