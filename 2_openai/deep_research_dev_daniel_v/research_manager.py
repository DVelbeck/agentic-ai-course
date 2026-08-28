from agents import Runner, trace, gen_trace_id
from pydantic import BaseModel
from search_agent import search_agent, search_tool
from planner_agent import planner_agent, planner_tool, WebSearchItem, WebSearchPlan
from writer_agent import writer_agent, writer_tool, ReportData
from email_agent import email_agent
from clarifier_agent import clarifying_tool
from agents import Agent
import asyncio


### Research Manager Agent approach

tools = [search_tool, clarifying_tool, planner_tool, writer_tool]
handoffs =[email_agent]
    
INSTRUCTIONS = """
You are the orchestrator for a multi-step research workflow.
Use the provided tools for planning, searching, writing, and evaluation, and delegate the email sending via the provided handoff agent. 
Never invent tool outputs. 
If a tool fails or returns invalid data, retry once with the same arguments.

Follow the steps carefully:
1. Call the clarify tool to obtain 3 clarifying questions. 
   
2. Call the answer tool to obtain the answers for the provided questions.

3. Call the planner tool to get a WebSearchPlan.

4. For each plan item, call the search tool with the item's search term.

5. Call the writer tool with the original query and a compact list of all search summaries.

6. Evaluate the report and give feedback if necessary.

7. Handoff to email_agent with the final report so it generates a subject, 
converts to clean HTML, sends the email, and returns subject and html_body;. 

You MUST use all of the tools and handoffs provided to you. 
"""

# The manager agent has access to all tools and handoffs, 
# and is responsible for orchestrating the entire research workflow, 
# including clarifying questions, research, and report generation.

class EmailOut(BaseModel):
    subject: str
    body_html: str
    markdown_report: str

manager_agent = Agent(
    name = 'ManagerAgent',
    instructions = INSTRUCTIONS,
    tools = tools,
    handoffs = handoffs,
    output_type=EmailOut
)


### Research Manager class approach

class ResearchManager:
    
    # The ResearchManager class provides a clean interface to run the entire research workflow, 
    # and can be used by external code (like a Gradio UI) to trigger the research process and receive updates and the final report.
    # 
    # Does not use handoffs or tools directly.
    async def run(self, query: str):
        """ Run the deep research process, yielding the status updates and the final report"""
        trace_id = gen_trace_id()
        with trace("Research trace", trace_id=trace_id):
            print(f"View trace: https://platform.openai.com/traces/trace?trace_id={trace_id}")
            yield f"View trace: https://platform.openai.com/traces/trace?trace_id={trace_id}"
            print("Starting research...")
            search_plan = await self.plan_searches(query)
            yield "Searches planned, starting to search..."     
            search_results = await self.perform_searches(search_plan)
            yield "Searches complete, writing report..."
            report = await self.write_report(query, search_results)
            yield "Report written, sending email..."
            await self.send_email(report)
            yield "Email sent, research complete"
            yield report.markdown_report
        

    async def plan_searches(self, query: str) -> WebSearchPlan:
        """ Plan the searches to perform for the query """
        print("Planning searches...")
        result = await Runner.run(
            planner_agent,
            f"Query: {query}",
        )
        print(f"Will perform {len(result.final_output.searches)} searches")
        return result.final_output_as(WebSearchPlan)

    async def perform_searches(self, search_plan: WebSearchPlan) -> list[str]:
        """ Perform the searches to perform for the query """
        print("Searching...")
        num_completed = 0
        tasks = [asyncio.create_task(self.search(item)) for item in search_plan.searches]
        results = []
        for task in asyncio.as_completed(tasks):
            result = await task
            if result is not None:
                results.append(result)
            num_completed += 1
            print(f"Searching... {num_completed}/{len(tasks)} completed")
        print("Finished searching")
        return results

    async def search(self, item: WebSearchItem) -> str | None:
        """ Perform a search for the query """
        input = f"Search term: {item.query}\nReason for searching: {item.reason}"
        try:
            result = await Runner.run(
                search_agent,
                input,
            )
            return str(result.final_output)
        except Exception:
            return None

    async def write_report(self, query: str, search_results: list[str]) -> ReportData:
        """ Write the report for the query """
        print("Thinking about report...")
        input = f"Original query: {query}\nSummarized search results: {search_results}"
        result = await Runner.run(
            writer_agent,
            input,
        )

        print("Finished writing report")
        return result.final_output_as(ReportData)
    
    async def send_email(self, report: ReportData) -> None:
        print("Writing email...")
        result = await Runner.run(
            email_agent,
            report.markdown_report,
        )
        print("Email sent")
        return report
