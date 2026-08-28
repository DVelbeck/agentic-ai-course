from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from crewai_tools import SerperDevTool
from pydantic import BaseModel, Field
from typing import List
from .tools.push_tool import send_push_notification


# If you want to run a snippet of code before or after the crew starts,
# you can use the @before_kickoff and @after_kickoff decorators
# https://docs.crewai.com/concepts/crews#example-crew-class-with-decorators


class TrendingTrip(BaseModel):
    """A model representing a trending trip"""

    name: str = Field(description="Name of the trending trip")
    location: str = Field(description="Location of the trending trip")
    reason: str = Field(description="Reason why the trip is trending")
    popularity_score: float = Field(description="Popularity score of the trending trip")


class TrendingTripList(BaseModel):
    """A model representing a list of trending trips"""

    trips: List[TrendingTrip] = Field(description="List of trending trips")


class TrendingTripResearch(BaseModel):
    """A model representing the research output for trending trips"""

    name: str = Field(description="Name of the trending trip")
    trending_position: str = Field(description="Trending position of the trip")
    future_trend: str = Field(description="Future trend prediction for the trip")
    interest_popularity: str = Field(description="Interest popularity of the trip")


class TrendingTripResearchList(BaseModel):
    """A model representing a list of trending trip research outputs"""

    research_outputs: List[TrendingTripResearch] = Field(
        description="List of trending trip research outputs"
    )


class TripRecommendation(BaseModel):
    """A model representing a single final trip recommendation"""

    name: str = Field(description="Name of the recommended trip")
    trending_position: str = Field(description="Trending position of the trip")
    future_trend: str = Field(description="Future trend prediction for the trip")
    interest_popularity: str = Field(
        description="Interest and popularity commentary for the trip"
    )
    rationale: str = Field(
        description="One-sentence rationale for why this destination was selected"
    )


class TripRecommendationOutput(BaseModel):
    """A model representing the final recommendation payload"""

    recommendation: TripRecommendation = Field(
        description="Single structured recommendation"
    )


@CrewBase
class PhototripPlanner:
    """PhototripPlanner crew"""

    agents_config: 'config/agents.yaml'
    tasks_config: 'config/tasks.yaml'

    # Learn more about YAML configuration files here:
    # Agents: https://docs.crewai.com/concepts/agents#yaml-configuration-recommended
    # Tasks: https://docs.crewai.com/concepts/tasks#yaml-configuration-recommended

    # If you would like to add tools to your agents, you can learn more about it here:
    # https://docs.crewai.com/concepts/agents#agent-tools
    @agent
    def trending_trip_finder(self) -> Agent:
        return Agent(
            config=self.agents_config["trending_trip_finder"], tools=[SerperDevTool()], 
            memory=True # adding memory so it doesn't pick the same trip over and over again
        )

    @agent
    def trending_trip_researcher(self) -> Agent:
        return Agent(
            config=self.agents_config["trending_trip_researcher"],
            tools=[SerperDevTool()], 
            memory=True # adding memory so it doesn't pick the same trip over and over again
        )

    @agent
    def trip_picker(self) -> Agent:
        return Agent(
            config=self.agents_config["trip_picker"],
            tools=[send_push_notification], 
            memory=True # adding memory so it doesn't pick the same trip over and over again
        )

    @task
    def find_trending_trips(self) -> Task:
        return Task(
            config=self.tasks_config["find_trending_trips"],
            output_pydantic=TrendingTripList,
        )

    @task
    def research_trending_trips(self) -> Task:
        return Task(
            config=self.tasks_config["research_trending_trips"],
            output_pydantic=TrendingTripResearchList,
        )
        
    @task
    def pick_best_trip(self) -> Task:
        return Task(
            config=self.tasks_config["pick_best_trip"],
            output_pydantic=TripRecommendationOutput,
        )

    @crew
    def crew(self) -> Crew:
        """Creates the PhototripPlanner crew"""
        # To learn how to add knowledge sources to your crew, check out the documentation:
        # https://docs.crewai.com/concepts/knowledge#what-is-knowledge

        manager = Agent(
            config=self.agents_config["manager"],
            allow_delegation=True # here we allow the manager to delegate tasks to other agents in the crew
        )
        
        return Crew(
            agents = self.agents,
            tasks = self.tasks,
            process=Process.hierarchical, # instead of sequential, we use a hierarchical process to allow the manager agent to delegate tasks to other agents in the crew
            verbose=True,
            manager_agent=manager, # the manager agent is responsible for delegating tasks to other agents in the crew
            memory=True,
        )
