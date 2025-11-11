from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List


@CrewBase
class ReadmeAgent():


    """Crew that generates a GitHub README from weekly progress text."""

    agents: List[BaseAgent]
    tasks: List[Task]

    # Single agent: readme_creator (from agents.yaml)
    @agent
    def readme_creator(self) -> Agent:
        return Agent(
            config=self.agents_config['readme_creator'],  # matches key in agents.yaml
            verbose=True
        )

    # Single task: readme_creating_task (from tasks.yaml)
    @task
    def readme_creating_task(self) -> Task:
        return Task(
            config=self.tasks_config['readme_creating_task'],  # matches key in tasks.yaml
        )

    # Define the crew
    @crew
    def crew(self) -> Crew:
        """Creates the ReadmeCreator crew"""
        return Crew(
            agents=self.agents,  # auto-created from @agent
            tasks=self.tasks,    # auto-created from @task
            process=Process.sequential,  # runs in order
            verbose=True
        )