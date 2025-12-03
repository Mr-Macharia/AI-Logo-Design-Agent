from crewai import Agent, Crew, Process, Task, LLM
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
from logo_design.tools.research_tool import search_tool, extractor_tool
from logo_design.tools.custom_tool import company_information_tool

import os
from dotenv import load_dotenv


load_dotenv()


llm_creative = LLM(
    model="azure/gpt-5-chat",
    temperature=0.5
)

@CrewBase
class LogoDesign():
    """LogoDesign crew"""

    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"


    @agent
    def brand_researcher(self) -> Agent:
        return Agent(
            config=self.agents_config['brand_researcher'], # type: ignore[index]
            tools=[search_tool, extractor_tool, company_information_tool],
            verbose=True   
        )

    @agent
    def concept_designer(self) -> Agent:
        return Agent(
            config=self.agents_config['concept_designer'], # type: ignore[index]
            reasoning=True,
            llm=llm_creative,
            tools=[search_tool, extractor_tool, company_information_tool],
            verbose=True
        )

    @agent
    def visual_identity_specialist(self) -> Agent:
        return Agent(
            config=self.agents_config['visual_identity_specialist'], # type: ignore[index]
            reasoning=True,
            llm=llm_creative,
            tools=[search_tool, extractor_tool, company_information_tool],
            verbose=True
        )
        
    @agent
    def brand_logo_designer(self) -> Agent:
        return Agent(
            config=self.agents_config['brand_logo_designer'], # type: ignore[index]
            reasoning=True,
            llm=llm_creative,
            tools=[search_tool, extractor_tool, company_information_tool],
            verbose=True
        )
    
    @agent
    def logo_quality_reviewer(self) -> Agent:
        return Agent(
            config=self.agents_config['logo_quality_reviewer'], # type: ignore[index]
            reasoning=True,
            allow_delegation=True,
            verbose=True
        )


    @task
    def brand_research_task(self) -> Task:
        return Task(
            config=self.tasks_config['brand_research_task'], # type: ignore[index]
        )

    @task
    def concept_design_task(self) -> Task:
        return Task(
            config=self.tasks_config['concept_design_task'], # type: ignore[index]
        )
    @task
    def visual_identity_task(self) -> Task:
        return Task(
            config=self.tasks_config['visual_identity_task'], # type: ignore[index]
        )
    @task
    def brand_logo_design_task(self) -> Task:
        return Task(
            config=self.tasks_config['brand_logo_design_task'], # type: ignore[index]
        )
    @task
    def logo_quality_review_task(self) -> Task:
        return Task(
            config=self.tasks_config['logo_quality_review_task'], # type: ignore[index]
        )
    
    @task
    def revise_branding_task(self) -> Task:
        return Task(
            config=self.tasks_config['revise_branding_task'], # type: ignore[index]
            context=[self.concept_design_task(), self.brand_logo_design_task(), self.logo_quality_review_task(), self.visual_identity_task()] 
        )

    @crew
    def crew(self) -> Crew:
        """LogoDesign crew"""

        
        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True
            # process=Process.hierarchical, # In case you wanna use that instead https://docs.crewai.com/how-to/Hierarchical/
        )
