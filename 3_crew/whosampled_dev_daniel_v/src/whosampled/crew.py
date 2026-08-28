from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task


@CrewBase
class WhoSampled:
    """WhoSampled crew - Research samples and covers in songs"""

    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    # ---- Agents ---- #
    @agent
    def original_track_detector(self) -> Agent:
        return Agent(config=self.agents_config["original_track_detector"], verbose=True)

    @agent
    def sample_origins_researcher(self) -> Agent:
        return Agent(
            config=self.agents_config["sample_origins_researcher"], verbose=True
        )

    @agent
    def cover_source_researcher(self) -> Agent:
        return Agent(config=self.agents_config["cover_source_researcher"], verbose=True)

    @agent
    def findings_compiler(self) -> Agent:
        return Agent(config=self.agents_config["findings_compiler"], verbose=True)

    # ---- Tasks ---- #

    @task
    def detect_original_source_task(self) -> Task:
        return Task(config=self.tasks_config["detect_original_source"])

    @task
    def identify_samples_task(self) -> Task:
        return Task(config=self.tasks_config["identify_samples"])

    @task
    def identify_covers_task(self) -> Task:
        return Task(config=self.tasks_config["identify_covers"])

    @task
    def compile_findings_task(self) -> Task:
        return Task(config=self.tasks_config["compile_findings_report"])

    @crew
    def crew(self) -> Crew:
        """Creates the WhoSampled crew"""
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )
