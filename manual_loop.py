from anthropic import Anthropic
from dotenv import load_dotenv

from tools import get_today, get_courses, get_assignments

load_dotenv()

tools = [
{
        "name": "get_today",
        "description": "Returns the current day's date. Use when the current date is needed.",
        "input_schema": {
            "type": "object",
            "properties": {},
            "required": []
        }
    },
{
        "name": "get_courses",
        "description": "Returns the list of courses. Use when the user wants to see their courses.",
        "input_schema": {
            "type": "object",
            "properties": {},
            "required": []
        }
    },
    {
        "name": "get_assignments",
        "description": "Returns assignments for a specific course. Use when the user asks about course assignments.",
        "input_schema": {
            "type": "object",
            "properties": {
                "course_name": {"type": "string"}
            },
            "required": ["course_name"]
        }
    }
]


tools_impls = {
        "get_today": get_today,
        "get_courses": get_courses,
        "get_assignments": get_assignments
}

client = Anthropic()

def run_with_tools(user_message: str) -> str:
    messages = [{"role": "user", "content": user_message}]

    while True:
        response = client.messages.create(
            model="claude-haiku-4-5-20251001", max_tokens=1024,
            tools=tools, messages=messages,
        )

        print(f"1- stop reason: {response.stop_reason}")
        print(f"Input tokens: {response.usage.input_tokens}")
        if response.stop_reason == "end_turn":
            return "".join(block.text for block in response.content
                                      if block.type == "text")

        # Otherwise - execute every tool the model asked for
        print(f"2- response.content: {response.content}")
        messages.append({"role": "assistant", "content": response.content})
        tool_results = []
        for block in response.content:
            if block.type == "tool_use":
                print(f"   -> calling {block.name}({block.input})")
                result = tools_impls[block.name](**block.input)
                tool_results.append({
                    "type":        "tool_result",
                    "tool_use_id": block.id,
                    "content":     str(result),
                })
        messages.append({"role": "user", "content": tool_results})


#print(run_with_tools("what courses am i taking?"))
print(run_with_tools("how many assignments do i have in all the courses?"))
