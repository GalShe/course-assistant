from langchain.agents import create_agent
from tools import get_today, get_courses, get_assignments, get_upcoming_deadlines, add_course, add_assignment, add_note
import asyncio
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client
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



# for prompt_text in test_prompts:
#     print(f"\nUser: {prompt_text}")
#     result = agent.invoke({"messages": [{"role": "user","content": prompt_text}]})
#
#     for message in result["messages"]:
#         if message.type == "ai":
#             for tool_call in message.tool_calls:
#                 print(tool_call["name"])
#
#
#     print(f"LLM:{result['messages'][-1].content}")


def print_available_tools(tools):
    print(tools)
    for tool in tools:
        print("----------")
        print(f'name: {tool.name}')
        print(f'description: {tool.description}')
        print(f'schema: {tool.input_schema}')


async def discover_mcp_tools():
    async with streamable_http_client("http://localhost:8001/mcp") as (r, w):
        async with ClientSession(r, w) as session:
            await session.initialize()
            mcp_tools = (await session.list_tools()).tools
            print_available_tools(mcp_tools)


if __name__ == "__main__":
    asyncio.run(discover_mcp_tools())
