
import asyncio
import sys
from pathlib import Path
from langchain.mcp import MCPAdapter
from langchain_anthropic import ChatAnthropic
from langchain.agents import create_agent
from dotenv import load_dotenv

load_dotenv()


test_prompts = [
     "What courses am I taking?",
     "Add the Introduction to Python course, lecturer Dr. David Shtetter, 5 credits",
     "Add an assignment called Homework 1 to the Introduction to Python course, due 15.1, weight 10",
     "Add the Introduction to Python course again",
     "Add an assignment called Exercise 1 to the Operating Systems course, due 20.1, weight 5",
     "What assignments are due in the next month?"
]


async def run_with_mcp():
    server_path = Path(__file__).parent / "mcp_server.py"
    config = {
        "mcpServers": {
            "courses": {
                "command": sys.executable,
                "args": [str(server_path), "stdio"]
            }
        }
    }

    async with MCPAdapter(config) as adapter:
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


if __name__ == "__main__":
    asyncio.run(run_with_mcp())