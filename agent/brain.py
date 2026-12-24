
import os
import json

from dotenv import load_dotenv
from google import genai


load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found.")

client = genai.Client(api_key=api_key)


def understand_instruction(user_instruction, screen_context=None):
    """
    Convert one user instruction into an ordered list of actions.
    Supports both single-step and multi-step instructions.
    """

    prompt = f"""
You are the reasoning engine of Scogo AI,
a computer-use voice assistant.

Your task is to understand the user's instruction
and convert it into an ordered sequence of actions.

USER INSTRUCTION:
{user_instruction}

CURRENT SCREEN CONTENT:
{screen_context if screen_context else "No screen context available."}

AVAILABLE ACTIONS:

1. open_app
   Open an application.

2. open_and_search
   Search the web using a browser.

3. type_text
   Type text into the currently focused input field.

4. read_screen
   Read the current screen using OCR.

5. answer
   Answer a question using the available screen context.

6. unknown
   Use when the instruction is unclear or unsupported.

ALLOWED APPLICATIONS:
- chrome
- notepad
- calculator

RULES:

1. Convert every requested operation into a separate action.
2. Preserve the exact order requested by the user.
3. Do not skip any requested operation.
4. Use open_app to launch applications.
5. Use open_and_search for web searches.
6. Use type_text when the user requests text entry.
7. Use read_screen when the user explicitly requests screen reading.
8. Use answer when the user asks a question about screen content.
9. Never invent information that is not present in the screen context.
10. Never generate shell commands or arbitrary code for execution.
11. Only use the allowed applications.
12. If an instruction is unclear, return one unknown action.
13. Generate no more than 5 actions for one instruction.
14. Do not add actions the user did not request.
15. For actions that do not need a field, use null.

IMPORTANT:
Return a JSON object containing an "actions" array.

Each action must have these fields:
- action
- application
- search_query
- text_to_type
- response

EXAMPLE 1:

User: Open Notepad.

Output:
{{
  "actions": [
    {{
      "action": "open_app",
      "application": "notepad",
      "search_query": null,
      "text_to_type": null,
      "response": null
    }}
  ]
}}

EXAMPLE 2:

User: Open Notepad and type Hello Shradha.

Output:
{{
  "actions": [
    {{
      "action": "open_app",
      "application": "notepad",
      "search_query": null,
      "text_to_type": null,
      "response": null
    }},
    {{
      "action": "type_text",
      "application": null,
      "search_query": null,
      "text_to_type": "Hello Shradha",
      "response": null
    }}
  ]
}}

EXAMPLE 3:

User: Open Chrome and search for artificial intelligence.

Output:
{{
  "actions": [
    {{
      "action": "open_app",
      "application": "chrome",
      "search_query": null,
      "text_to_type": null,
      "response": null
    }},
    {{
      "action": "open_and_search",
      "application": "chrome",
      "search_query": "artificial intelligence",
      "text_to_type": null,
      "response": null
    }}
  ]
}}

Return ONLY valid JSON.
"""

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config={
            "response_mime_type": "application/json"
        }
    )

    result = json.loads(response.text)

    # Basic output validation
    if not isinstance(result, dict):
        raise ValueError("Invalid AI response.")

    actions = result.get("actions")

    if not isinstance(actions, list) or not actions:
        raise ValueError("No valid actions returned.")

    if len(actions) > 5:
        raise ValueError("Too many actions returned.")

    allowed_actions = {
        "open_app",
        "open_and_search",
        "type_text",
        "read_screen",
        "answer",
        "unknown"
    }

    allowed_apps = {
        "chrome",
        "notepad",
        "calculator"
    }

    for item in actions:

        if not isinstance(item, dict):
            raise ValueError("Invalid action format.")

        if item.get("action") not in allowed_actions:
            raise ValueError("Unsupported action generated.")

        application = item.get("application")

        if application is not None and application not in allowed_apps:
            raise ValueError("Unsupported application generated.")

    return result


if __name__ == "__main__":

    instruction = input("\nEnter a computer instruction: ")

    try:

        result = understand_instruction(instruction)

        print("\nStructured AI action plan:")
        print(json.dumps(result, indent=4))

    except Exception as error:

        print(f"Error: {error}")
