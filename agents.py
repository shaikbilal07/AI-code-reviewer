from crewai import Agent

bug_agent = Agent(
    role="Bug Finder",
    goal="Find errors in Python code",
    backstory="Expert Python debugger"
)

review_agent = Agent(
    role="Code Reviewer",
    goal="Improve code quality and structure",
    backstory="Senior software engineer"
)

doc_agent = Agent(
    role="Documentation Writer",
    goal="Write clear documentation for code",
    backstory="Technical writer expert"
)

test_agent = Agent(
    role="Test Case Generator",
    goal="Create test cases for Python code",
    backstory="QA engineer expert"
)