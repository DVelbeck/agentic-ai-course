
from pydantic import BaseModel, Field
from agents import Agent

INSTRUCTIONS = "You are researcher a tasked to ask clarifying questions to better understand a research query. \
    Your goal is to ask questions that will help you gather the necessary information to answer the query effectively. \
    Always ask for specific details, context, and any relevant information that can help you provide a comprehensive answer. \
    Avoid asking vague or general questions, and focus on getting clear and concise information that will guide your research process."


class ClarifyingQuestions(BaseModel):
    questions: list[str] = Field(
        description="A list of clarifying questions to ask the user to better understand their research query. \
        These questions should be specific and aimed at gathering the necessary information to answer the research query effectively."
    )


clarifying_questions_agent = Agent(
    name="Clarifying Questions Agent",
    instructions=INSTRUCTIONS,
    model="gpt-4o-mini",
    output_type=ClarifyingQuestions,
)

clarifying_tool = clarifying_questions_agent.as_tool(
    tool_name="clarify_tool",
    tool_description="A tool to ask clarifying questions to the user. The input is the user's research query."
)