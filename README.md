# Course Assistant

A course assistant that manages courses and assignments in natural language.
It uses an LLM (Claude, through LangChain) that calls Python tools to read and write JSON files.

## Setup (Windows)

```
git clone https://github.com/GalShe/course-assistant.git
cd course-assistant
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Create a file named `.env` in the project folder with your own API key:

```
ANTHROPIC_API_KEY=your-key-here
```

## Run

```
python agent.py
```

The script sends the requests in `test_prompts` one by one, and prints the tools that were called and the answer.
To try other requests, edit the `test_prompts` list in `agent.py`.

Note: every run can add data to the files in `data/`. To restore them:

```
git checkout -- data/
```

## Files

- `tools.py` - the seven tools
- `agent.py` - the LangChain agent
- `manual_loop.py` - the manual tool calling loop (stage 2)
- `data/` - courses and assignments
- `submission.pdf` - the submission page

`manual_loop.py` no longer runs since `@tool` was added to the functions in `tools.py`.
The working version is in commit `b33ad3b`.