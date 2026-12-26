from langchain.agents import create_agent
from tools import get_today, get_courses, get_assignments, get_upcoming_deadlines, add_course, add_assignment, add_note

from dotenv import load_dotenv

load_dotenv()

agent = create_agent(
    model="claude-haiku-4-5-20251001",
    tools=[get_today, get_courses, get_assignments, get_upcoming_deadlines, add_course, add_assignment, add_note],
    system_prompt="You are a helpful course assistant, use the tools to answer any questions, do not add a course that already exists, do not add an assignment to a course that doesnt exist"

)

test_prompts = [
     "What courses am I taking?",
     "Add the Ethics course, lecturer Dr. David Shtetter, 2 credits",
     "Add an assignment called Homework 1 to the Ethics course, due 15.1, weight 10",
     "Add the Ethics course again",
     "Add an assignment called Exercise 1 to the Operating Systems course, due 20.1, weight 5",
     "What assignments are due in the next month?",
     "What are the assignments in the AI-Driven Programming course?",
     "And when is the first one due?"
]



for prompt_text in test_prompts:
    print(f"\nUser: {prompt_text}")
    result = agent.invoke({"messages": [{"role": "user","content": prompt_text}]})

    for message in result["messages"]:
        if message.type == "ai":
            for tool_call in message.tool_calls:
                print(tool_call["name"])


    print(f"LLM:{result['messages'][-1].content}")
