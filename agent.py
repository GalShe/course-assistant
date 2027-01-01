
import asyncio
import sys

from langchain.mcp import MCPAdapter
#from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_anthropic import ChatAnthropic
from langchain.agents import create_agent
from dotenv import load_dotenv

load_dotenv()
SERVER_SCRIPT = "mcp_server.py"

# agent = create_agent(
#     model="claude-haiku-4-5-20251001",
#     tools=[get_today, get_courses, get_assignments, get_upcoming_deadlines, add_course, add_assignment, add_note],
#     system_prompt="You are a helpful course assistant, use the tools to answer any questions, do not add a course that already exists, do not add an assignment to a course that doesnt exist"
#
# )

test_prompts = [
     "What courses am I taking?",
     "Add the Introduction to Python course, lecturer Dr. David Shtetter, 5 credits",
     "Add an assignment called Homework 1 to the Introduction to Python course, due 15.1, weight 10",
     "Add the Introduction to Python course again",
     "Add an assignment called Exercise 1 to the Operating Systems course, due 20.1, weight 5",
     "What assignments are due in the next month?",
     # "What are the assignments in the AI-Driven Programming course?",
     # "And when is the first one due?"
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


async def run_with_mcp():
    async with MCPAdapter("http://localhost:8001/mcp") as adapter:
        tools = await adapter.list_tools()

        model = ChatAnthropic(model="claude-sonnet-4-6")
        agent = create_agent(
            model=model,
            tools=tools,
            system_prompt="You are a helpful course assistant, use the tools to answer any questions, do not add a course that already exists, do not add an assignment to a course that doesnt exist"
        )

        messages = []
        while True:
            user_message = input("User: ")
            if user_message == "exit":
                break
            messages.append({"role": "user", "content": user_message})
            print(f"Messages sent: {len(messages)}")
            response = await agent.ainvoke({"messages": messages})
            messages = response["messages"]

            print(f"\nLLM: {response['messages'][-1].content}")


# async def run_with_mcp(user_message: str):
#     client = MultiServerMCPClient(
#          {
#             "course-assistant": {
#                 "command": sys.executable,
#                 "args": [SERVER_SCRIPT, "stdio"],
#                 "transport": "stdio",
#             }
#         }
#     )
#
#     tools = await client.get_tools()
#
#     model = ChatAnthropic(model="claude-sonnet-4-6")
#     agent = create_agent(model, tools)
#
#     print(f"User: {user_message}\n")
#     response = await agent.ainvoke({"messages": user_message})
#     print(f"\nLLM: {response['messages'][-1].content}")

if __name__ == "__main__":
    asyncio.run(run_with_mcp())