from anthropic import Anthropic
from langchain.agents import create_agent
from tools import get_today, get_courses, get_assignments, get_upcoming_deadlines, add_course, add_assignment, add_note
import asyncio
import sys
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv

load_dotenv()
SERVER_SCRIPT = "tools.py"

# agent = create_agent(
#     model="claude-haiku-4-5-20251001",
#     tools=[get_today, get_courses, get_assignments, get_upcoming_deadlines, add_course, add_assignment, add_note],
#     system_prompt="You are a helpful course assistant, use the tools to answer any questions, do not add a course that already exists, do not add an assignment to a course that doesnt exist"
#
# )
#
# test_prompts = [
#      "What courses am I taking?",
#      "Add the Ethics course, lecturer Dr. David Shtetter, 2 credits",
#      "Add an assignment called Homework 1 to the Ethics course, due 15.1, weight 10",
#      "Add the Ethics course again",
#      "Add an assignment called Exercise 1 to the Operating Systems course, due 20.1, weight 5",
#      "What assignments are due in the next month?",
#      "What are the assignments in the AI-Driven Programming course?",
#      "And when is the first one due?"
# ]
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


# def print_available_tools(tools):
#     print(tools)
#     for tool in tools:
#         print("----------")
#         print(f'name: {tool.name}')
#         print(f'description: {tool.description}')
#         print(f'schema: {tool.input_schema}')
#
#
# async def discover_mcp_tools():
#     async with streamable_http_client("http://localhost:8001/mcp") as (r, w):
#         async with ClientSession(r, w) as session:
#             await session.initialize()
#             mcp_tools = (await session.list_tools()).tools
#             print_available_tools(mcp_tools)
#
#
# if __name__ == "__main__":
#     asyncio.run(discover_mcp_tools())
# client = Anthropic()
#
# async def run_with_mcp(user_message: str):
#     async with streamable_http_client("http://localhost:8001/mcp") as (r, w):
#         async with ClientSession(r, w) as session:
#             await session.initialize()
#
#             # 1. Discover tools automatically
#             mcp_tools = (await session.list_tools()).tools
#             tools = [
#                 {
#                     "name": t.name,
#                     "description": t.description,
#                     "input_schema": t.input_schema,
#                 }
#                 for t in mcp_tools
#             ]
#             print(f"User: {user_message}\n")
#
#             messages = [{"role": "user", "content": user_message}]
#
#             # 2. Agentic loop
#             while True:
#                 response = client.messages.create(
#                     model="claude-sonnet-4-6",
#                     max_tokens=1024,
#                     tools=tools,
#                     messages=messages,
#                 )
#
#                 # 3. If LLM wants to call tools
#                 if response.stop_reason == "tool_use":
#                     tool_results = []
#
#                     for block in response.content:
#                         if block.type == "tool_use":
#                             print(f"  -> {block.name}")
#                             result = await session.call_tool(block.name, block.input)
#                             tool_results.append({
#                                 "type": "tool_result",
#                                 "tool_use_id": block.id,
#                                 "content": "\n".join(c.text for c in result.content if hasattr(c, "text")),
#                             })
#
#                     # Add assistant response + tool results to history
#                     messages.append({"role": "assistant", "content": response.content})
#                     messages.append({"role": "user", "content": tool_results})
#
#                 # 4. Final answer
#                 else:
#                     final_text = next(
#                         b.text for b in response.content if hasattr(b, "text")
#                     )
#                     print(f"\nLLM: {final_text}")
#                     break
# if __name__ == "__main__":
#     asyncio.run(run_with_mcp("what are the upcoming deadlines for the next month?"))

# async def run_with_mcp(user_message: str):
#     client = MultiServerMCPClient(
#     {
#         "course-assistant": {
#             "url": "http://localhost:8001/mcp",
#             "transport": "streamable_http",
#         }
#     }
#     )
#
#     tools = await client.get_tools()
#     model = ChatAnthropic(model="claude-sonnet-4-6")
#     agent = create_agent(model, tools)
#
#
#
#     print(f"User: {user_message}\n")
#     response = await agent.ainvoke({"messages": user_message})
#     print(f"\nLLM: {response['messages'][-1].content}")
async def run_with_mcp(user_message: str):
    client = MultiServerMCPClient(
         {
            "course-assistant": {
                "command": sys.executable,
                "args": [SERVER_SCRIPT, "stdio"],
                "transport": "stdio",
            }
        }
    )

    tools = await client.get_tools()

    model = ChatAnthropic(model="claude-sonnet-4-6")
    agent = create_agent(model, tools)

    print(f"User: {user_message}\n")
    response = await agent.ainvoke({"messages": user_message})
    print(f"\nLLM: {response['messages'][-1].content}")


if __name__ == "__main__":
    asyncio.run(run_with_mcp("what are the upcoming deadlines for the next month?"))