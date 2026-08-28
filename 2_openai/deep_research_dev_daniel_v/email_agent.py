import os
from typing import Dict
from dotenv import load_dotenv

import requests


# import sendgrid NOT USED 
# from sendgrid.helpers.mail import Email, Mail, Content, To
from agents import Agent, function_tool


load_dotenv(override=True)


# For pushover
pushover_user = os.getenv("PUSHOVER_USER")
pushover_token = os.getenv("PUSHOVER_TOKEN")
pushover_url = "https://api.pushover.net/1/messages.json"

if pushover_user:
    print(f"Pushover user found and starts with {pushover_user[0]}")
else:
    print("Pushover user not found")

if pushover_token:
    print(f"Pushover token found and starts with {pushover_token[0]}")
else:
    print("Pushover token not found")

def push(message) -> requests.Response:
    payload = {"user": pushover_user, "token": pushover_token, "message": message}
    return requests.post(pushover_url, data=payload)



@function_tool
def send_email(subject: str, html: str) -> Dict[str, str]:
    """ This function simulates sending an email. In a real implementation, you would integrate with an email service provider to send the email."""
    # print(f"Sending email to PushOver with subject '{subject}' and body:\n{html}")
    # Here you would integrate with an actual email sending service like SendGrid, SES, etc.
    # For this example, we just print the email to the console.
    response = push(f"Email: {subject}\n{html}")
    return {"status": 'success' if response.status_code == 200 else 'failure'}


# @function_tool
# def send_email(subject: str, html_body: str) -> Dict[str, str]:
#     """Send an email with the given subject and HTML body"""
#     sg = sendgrid.SendGridAPIClient(api_key=os.environ.get("SENDGRID_API_KEY"))
#     from_email = Email("ed@edwarddonner.com")  # put your verified sender here
#     to_email = To("ed.donner@gmail.com")  # put your recipient here
#     content = Content("text/html", html_body)
#     mail = Mail(from_email, to_email, subject, content).get()
#     response = sg.client.mail.send.post(request_body=mail)
#     print("Email response", response.status_code)
#     return "success"


INSTRUCTIONS = """You are able to send a nicely formatted HTML email based on a detailed report.
You will be provided with a detailed report. You should use your tool to send one email, providing the 
report converted into clean, well presented HTML with an appropriate subject line."""

email_agent = Agent(
    name="Email agent",
    instructions=INSTRUCTIONS,
    tools=[send_email],
    model="gpt-4o-mini",
)