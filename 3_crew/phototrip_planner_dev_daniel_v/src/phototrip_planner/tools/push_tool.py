"""CrewAI tool for delivering notifications through Pushover."""

import os

from crewai.tools import tool
from dotenv import load_dotenv
import requests


load_dotenv(override=True)


@tool("send_push_notification")
def send_push_notification(message: str) -> str:
    """Send a concise status notification to the configured Pushover account."""
    user = os.getenv("PUSHOVER_USER")
    token = os.getenv("PUSHOVER_TOKEN")

    if not user or not token:
        return "Pushover is not configured. Set PUSHOVER_USER and PUSHOVER_TOKEN."

    try:
        response = requests.post(
            "https://api.pushover.net/1/messages.json",
            data={"user": user, "token": token, "message": message},
            timeout=10,
        )
        if response.status_code == 200:
            return "Pushover notification sent successfully."
        return f"Pushover notification failed with status {response.status_code}."
    except requests.RequestException as error:
        return f"Pushover notification could not be delivered: {error}."
