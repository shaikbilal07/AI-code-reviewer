from crewai import Task, Crew, Process
from agents import bug_agent, review_agent, doc_agent, test_agent

def run_crew(code):

    bug_task = Task(
        description=f"Find bugs in this code:\n{code}",
        agent=bug_agent,
        expected_output="List of bugs"
    )

    review_task = Task(
        description=f"Review and improve this code:\n{code}",
        agent=review_agent,
        expected_output="Improved code suggestions"
    )

    doc_task = Task(
        description=f"Write documentation for this code:\n{code}",
        agent=doc_agent,
        expected_output="Code documentation"
    )

    test_task = Task(
        description=f"Generate test cases for this code:\n{code}",
        agent=test_agent,
        expected_output="Test cases"
    )

    crew = Crew(
        agents=[bug_agent, review_agent, doc_agent, test_agent],
        tasks=[bug_task, review_task, doc_task, test_task],
        process=Process.sequential
    )

    return crew.kickoff()