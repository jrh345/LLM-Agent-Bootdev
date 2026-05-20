import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import system_prompt
from functions.call_function import available_functions, call_function
import argparse

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("environment var not found")
    client = genai.Client(api_key=api_key)
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    for _ in range(20):
        client_response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions],
                system_instruction=system_prompt,
                temperature=0,
            ),
        )

        if args.verbose:
            print(f"Prompt tokens: {client_response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {client_response.usage_metadata.candidates_token_count}")

        # Add ALL candidates to conversation history before handling function calls
        if client_response.candidates:
            for candidate in client_response.candidates:
                messages.append(candidate.content)

        if client_response.function_calls:
            function_results = []
            for function_call in client_response.function_calls:
                function_call_result = call_function(function_call, verbose=args.verbose)

                if not function_call_result.parts:
                    raise Exception("function call result has no parts")
                if function_call_result.parts[0].function_response is None:
                    raise Exception("function call result has no function_response")
                if function_call_result.parts[0].function_response.response is None:
                    raise Exception("function call result has no response")

                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")

                function_results.append(function_call_result.parts[0])

            # Append function results back into the conversation
            messages.append(types.Content(role="user", parts=function_results))

        else:
            # No function calls — model is done, print final response
            print(client_response.text)
            return

    print("Error: max iterations reached without a final response")
    exit(1)

if __name__ == "__main__":
    main()
