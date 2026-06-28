import os
import json
import requests #requests → to call the API

from dotenv import load_dotenv #python-dotenv → to read API key from .env

from tools import country_info
from memory import load_memory, save_memory
from prompts import SYSTEM_PROMPT

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
print("DEBUG KEY =", OPENROUTER_API_KEY)

MODEL = "openrouter/auto"   # you can change this

OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

# -----------------------------
# Tool schema shown to the LLM
# -----------------------------
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "country_info",
            "description": "Get information about a country.",
            "parameters": {
                "type": "object",
                "properties": {
                    "country": {
                        "type": "string",
                        "description": "Country name"
                    }
                },
                "required": ["country"]
            }
        }
    }
]

# --------------------------------
# Map tool name to Python function
# --------------------------------
TOOL_FUNCTIONS = {
    "country_info": country_info
}


def call_llm(messages,use_tools=True):
    """
    Sends messages + tools to OpenRouter and returns the model response.
    """
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
    "model": MODEL,
    "messages": messages,
    
}
    if use_tools:
     payload["tools"] = TOOLS

    response = requests.post(OPENROUTER_URL, headers=headers, json=payload)
    response.raise_for_status()
    data = response.json()

    return data


def run_tool(tool_call):

    tool_name = tool_call["function"]["name"]

    if "." in tool_name:
        tool_name = tool_name.split(".")[-1]

    arguments = tool_call["function"]["arguments"]


    tool_args = json.loads(arguments)


    if tool_name in TOOL_FUNCTIONS:

        result = TOOL_FUNCTIONS[tool_name](**tool_args)

        return json.dumps(result, indent=2)

    return f"Tool {tool_name} not found"


def agent_loop(user_input):

    memory = load_memory()

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]
    messages.extend(memory)
    messages.append({"role": "user", "content": user_input})

    max_steps = 5

    for step in range(max_steps):

        # First LLM call
        result = call_llm(messages)
        message = result["choices"][0]["message"]

        messages.append(message)

        # If tool is requested
        if message.get("tool_calls"):

            for tool_call in message["tool_calls"]:

                tool_result = run_tool(tool_call)

                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call["id"],
                    "name": tool_call["function"]["name"],
                    "content": tool_result
                })

            # Second LLM call
            result = call_llm(messages,use_tools=False)
            message = result["choices"][0]["message"]

            final_answer = message.get("content", "No response generated.")
            save_memory(messages[1:])
            return final_answer

        else:

            final_answer = message.get("content", "No response generated.")
            save_memory(messages[1:])
            return final_answer

    return "Stopped: maximum tool loop steps reached."
   

if __name__ == "__main__":
    print("Beginner Agent is running. Type 'exit' to stop.\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        try:
            answer = agent_loop(user_input)
            print("Agent:", answer)
        except Exception as e:
            print("Error:", e)