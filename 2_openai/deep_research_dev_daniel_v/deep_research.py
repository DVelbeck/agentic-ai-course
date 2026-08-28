import os

import gradio as gr
from dotenv import load_dotenv
# from research_manager import ResearchManager
# from dns.resolver import query
# from clarifier_agent import clarifying_questions_agent
from research_manager import manager_agent, EmailOut
from agents import Runner, trace

load_dotenv(override=True)

########################################################################################################################

### Research Manager class approach


# Below is an example of how you might build a research agent 
# with a clarifying question step, without handoffs, 
# to show the step by step process more clearly.

# async def clarify_query(query: str):
#     result = await Runner.run(clarifying_questions_agent, query)
#     questions = result.final_output.questions
#     q1 = questions[0] if len(questions) > 0 else "Clarifying Question 1"
#     q2 = questions[1] if len(questions) > 1 else "Clarifying Question 2"
#     q3 = questions[2] if len(questions) > 2 else "Clarifying Question 3"
#     return (
#         gr.update(label=q1, value=""),
#         gr.update(label=q2, value=""),
#         gr.update(label=q3, value=""),
#         gr.update(visible=True),  # clarifying_section
#         gr.update(visible=True),  # run_button
#     )

# async def run(query: str, ans1: str, ans2: str, ans3: str):
#     combined = query
#     answers = [a for a in [ans1, ans2, ans3] if a and a.strip()]
#     if answers:
#         combined += "\n\nAdditional context:\n" + "\n".join(f"- {a}" for a in answers)
#     async for chunk in ResearchManager().run(combined):
#         yield chunk

# with gr.Blocks(theme=gr.themes.Default(primary_hue="sky")) as ui:
#     gr.Markdown("# Deep Research")

#     # Step 1: research question is always visible
#     query_textbox = gr.Textbox(label="What topic would you like to research?")
#     clarify_button = gr.Button("Submit", variant="secondary")

#     # Step 2: clarifying questions section — hidden until query is submitted
#     with gr.Column(visible=False) as clarifying_section:
#         gr.Markdown("## Clarifying Questions")
#         clar_q1 = gr.Textbox(label="Question 1", interactive=True)
#         clar_q2 = gr.Textbox(label="Question 2", interactive=True)
#         clar_q3 = gr.Textbox(label="Question 3", interactive=True)

#     # Step 3: run button — hidden until clarifying questions are shown
#     run_button = gr.Button("Run Research", variant="primary", visible=False)

#     report = gr.Markdown(label="Report")

#     clarify_outputs = [clar_q1, clar_q2, clar_q3, clarifying_section, run_button]
#     clarify_button.click(fn=clarify_query, inputs=query_textbox, outputs=clarify_outputs)
#     query_textbox.submit(fn=clarify_query, inputs=query_textbox, outputs=clarify_outputs)

#     run_button.click(fn=run, inputs=[query_textbox, clar_q1, clar_q2, clar_q3], outputs=report)

#######################################################################################################################

### Research Manager agent approach

# Below is a simplified version of the above, with the clarifying question within handoffs 
# to show the overall flow more clearly.

async def run(query: str):  
    """ This function orchestrates the entire research workflow, including clarifying questions, research, and report generation.
    It uses the manager_agent which has access to all tools and handoffs, including the clarifying question step. 
    The function yields status updates and the final report markdown as it progresses through the workflow."""
    with trace("Research Manager Agent Trace"):
        result = await Runner.run(manager_agent, f"User query: {query}")
        
    report_md = ""
    try:
        email_out = result.final_output_as(EmailOut)
        report_md = (email_out.markdown_report or "").strip()
    except Exception:
        
        raw = getattr(result, "final_output", result)
        if isinstance(raw, dict):
            report_md = raw.get("markdown_report") or raw.get("report_markdown") or str(raw)
        else:
            report_md = str(raw)

    yield "Done ✅", report_md

with gr.Blocks(theme=gr.themes.Default(primary_hue='sky')) as ui:
    #  Here we build a simple Gradio interface to interact with the research manager agent.
    gr.Markdown('## Deep Research Agent Project')
    query_textbox = gr.Textbox(label='What topic would you like to research?',
                                placeholder='e.g., latest news about GenAI',
                                lines=8, max_lines=20, scale=2)
    run_button = gr.Button('Start Research', variant='primary')
    status = gr.Markdown(label='Status')
    report = gr.Markdown(label='Research Report')

    run_button.click(fn=run, inputs=query_textbox, outputs=[status, report])
    query_textbox.submit(fn=run, inputs=query_textbox, outputs=[status, report])

ui.launch(inbrowser=True)