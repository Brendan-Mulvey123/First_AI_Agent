import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
from prompts import *
from call_function import *



def main():

    load_dotenv()
    print("Hello from first-ai-agent!")
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key == None:
        raise RuntimeError("Failed to load Gemini Key")
    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    Function_result_list_candidates = []
    # Now we can access `args.user_prompt`
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    available_functions = types.Tool(function_declarations=[schema_get_files_info, schema_get_file_content, schema_run_python_file, schema_write_to_file],)
    for _ in range(20):
        # call the model, handle responses, etc.
        response = client.models.generate_content(model='gemini-2.5-flash', contents=messages, config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt))
        if response.candidates != None:
            for can1 in response.candidates:
                messages.append(can1.content)
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
        print(f"The response text is {response.text}")

        if response.function_calls != None:
            for function_call1 in response.function_calls:
                print(f"Calling function main.py: {function_call1.name}({function_call1.args})")
                function_call_result = call_function(function_call1, args.verbose)
                if not function_call_result.parts:
                    raise Exception(f"Function call {function_call1.name} did not return any result contents")
                if function_call_result.parts[0].function_response == None:
                    raise Exception(f"Function call {function_call1.name} does not have any part 0 response contents")
                if function_call_result.parts[0].function_response.response == None:
                    raise Exception(f"Function call {function_call1.name} does not have any part 0 response contents")
                Function_result_list.append(function_call_result.parts[0])
                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
                messages.append(types.Content(role="user", parts=Function_result_list))
        else:
            if response.text:
                #No text or function calls.  Finished talking to Gemini.
                print("Conversation finished")
                exit(0)
    print(f"For loop exceeded 20 loops.  Exiting with error")
    exit(1)


if __name__ == "__main__":
    main()
