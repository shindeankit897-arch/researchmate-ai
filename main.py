import os
import json

from dotenv import load_dotenv
from openai import OpenAI

from tools.wikipedia_search import search_wikipedia
from tools.calculator import calculate


# Load environment variables
load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

MODEL = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")


# Define available AI tools
tools = [

    {
        "type": "function",
        "name": "search_wikipedia",
        "description": "Search Wikipedia for information about a topic.",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "Topic to research."
                }
            },
            "required": ["query"],
            "additionalProperties": False
        },
        "strict": True
    },

    {
        "type": "function",
        "name": "calculate",
        "description": "Perform mathematical calculations.",
        "parameters": {
            "type": "object",
            "properties": {
                "expression": {
                    "type": "string",
                    "description": "Mathematical expression."
                }
            },
            "required": ["expression"],
            "additionalProperties": False
        },
        "strict": True
    }

]


# Execute selected tools
def execute_tool(tool_name, arguments):

    if tool_name == "search_wikipedia":

        return search_wikipedia(
            arguments["query"]
        )

    elif tool_name == "calculate":

        return calculate(
            arguments["expression"]
        )

    return {
        "success": False,
        "error": "Unknown tool"
    }


# Main AI agent
def ask_research_agent(question):

    conversation = [
        {
            "role": "user",
            "content": question
        }
    ]

    max_iterations = 5

    for iteration in range(max_iterations):

        response = client.responses.create(
            model=MODEL,

            instructions="""
            You are ResearchMate AI, an intelligent research assistant.

            You have access to these tools:

            1. Wikipedia Search:
               Use for researching topics.

            2. Calculator:
               Use for mathematical calculations.

            Select tools based on the user's request.

            You can call multiple tools when necessary.

            Never invent tool results.
            Explain your findings clearly.
            """,

            input=conversation,
            tools=tools
        )

        # Add model output to conversation
        conversation.extend(response.output)

        # Find function calls
        function_calls = [
            item for item in response.output
            if item.type == "function_call"
        ]

        # No more tools required
        if not function_calls:

            return response.output_text

        # Execute every requested tool
        for tool_call in function_calls:

            tool_name = tool_call.name

            arguments = json.loads(
                tool_call.arguments
            )

            print(f"\n[AI selected tool: {tool_name}]")

            result = execute_tool(
                tool_name,
                arguments
            )

            print(f"[Tool execution completed: {tool_name}]")

            # Return result to the AI
            conversation.append({

                "type": "function_call_output",

                "call_id": tool_call.call_id,

                "output": json.dumps(result)

            })

    return "Maximum tool execution limit reached."


# Application entry point
if __name__ == "__main__":

    print("=" * 45)
    print("          RESEARCHMATE AI")
    print("          MULTI-TOOL AGENT")
    print("=" * 45)

    question = input("\nEnter your research question: ")

    try:

        answer = ask_research_agent(question)

        print("\nRESEARCHMATE AI RESPONSE")
        print("-" * 45)

        print(answer)

    except Exception as error:

        print("\nApplication Error:", error)