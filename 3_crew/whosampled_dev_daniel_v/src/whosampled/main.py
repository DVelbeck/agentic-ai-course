#!/usr/bin/env python
import sys
import warnings

from datetime import datetime
from whosampled.crew import WhoSampled

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")


def run_crew():
    """
    Run the crew to research samples and covers for a given song.
    """
    song_title = input("Enter song query (Artist - Title): ").strip()

    if not song_title:
        print("Song query cannot be empty")
        return

    inputs = {"song_title": song_title, "current_year": str(datetime.now().year)}

    try:
        WhoSampled().crew().kickoff(inputs=inputs)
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
    song_title = input("Enter song query (Artist - Title): ").strip()

    inputs = {"song_title": song_title, "current_year": str(datetime.now().year)}

    try:
        WhoSampled().crew().train(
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
        WhoSampled().crew().replay(task_id=sys.argv[1])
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
    song_title = input("Enter song query (Artist - Title): ").strip()

    inputs = {"song_title": song_title, "current_year": str(datetime.now().year)}

    try:
        WhoSampled().crew().test(
            n_iterations=n_iterations, eval_llm=eval_llm, inputs=inputs
        )
    except Exception as e:
        print(f"An error occurred while testing the crew: {e}")

if __name__ == "__main__":
    run_crew()  