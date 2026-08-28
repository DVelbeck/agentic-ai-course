#!/usr/bin/env python
import sys
import warnings
from datetime import datetime

# Must run before any HTTPS client / env-dependent import below.
import truststore
from dotenv import load_dotenv

truststore.inject_into_ssl()
load_dotenv(override=True)

from crypto_explainer.crew import CryptoExplainer

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")


def run():
    """
    Run the crew to analyze and explain a cryptocurrency.
    """
    cryptocurrency = input("Enter cryptocurrency to analyze: ").strip()

    if not cryptocurrency:
        print("Cryptocurrency cannot be empty")
        return

    now = datetime.now()
    slug = "_".join(cryptocurrency.lower().split())
    inputs = {
        "cryptocurrency": cryptocurrency,
        "current_year": str(now.year),
        "crypto_slug": slug,
        "report_date": now.strftime("%Y-%m-%d:%H-%M-%S"),
    }

    try:
        CryptoExplainer().crew().kickoff(inputs=inputs)
    except Exception as e:
        print(f"An error occurred while running the crew: {e}")


def train():
    """
    Train the crew for a given number of iterations.
    """
    if len(sys.argv) < 3:
        print("Usage: train <iterations> <filename>")
        return

    n_iterations = int(sys.argv[1])
    filename = sys.argv[2]
    cryptocurrency = input("Enter cryptocurrency to analyze: ").strip()

    inputs = {"cryptocurrency": cryptocurrency, "current_year": str(datetime.now().year)}

    try:
        CryptoExplainer().crew().train(
            n_iterations=n_iterations, filename=filename, inputs=inputs
        )
    except Exception as e:
        print(f"An error occurred while training the crew: {e}")


def replay():
    """
    Replay the crew execution from a specific task.
    """
    if len(sys.argv) < 2:
        print("Usage: replay <task_id>")
        return

    try:
        CryptoExplainer().crew().replay(task_id=sys.argv[1])
    except Exception as e:
        print(f"An error occurred while replaying the crew: {e}")


def test():
    """
    Test the crew execution and return the results.
    """
    if len(sys.argv) < 3:
        print("Usage: test <iterations> <eval_llm>")
        return

    n_iterations = int(sys.argv[1])
    eval_llm = sys.argv[2]
    cryptocurrency = input("Enter cryptocurrency to analyze: ").strip()

    inputs = {"cryptocurrency": cryptocurrency, "current_year": str(datetime.now().year)}

    try:
        CryptoExplainer().crew().test(
            n_iterations=n_iterations, eval_llm=eval_llm, inputs=inputs
        )
    except Exception as e:
        print(f"An error occurred while testing the crew: {e}")


if __name__ == "__main__":
    run()
