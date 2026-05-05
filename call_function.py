from google import genai
from google.genai import types
import sys
sys.path.append('./functions')
from get_files_info import get_files_info
from get_file_content import get_file_content
from Run_Python_File import run_python_file
from write_to_file import write_file

def call_function(function_call, verbose=False):
    if verbose == True:
        print(f"Calling function: {function_call.name}({function_call.args})")
    else:
        print(f" - Calling function: {function_call.name}")

    function_map = {
        "get_files_info": get_files_info,
        "get_file_content": get_file_content,
        "run_python_file": run_python_file,
        "write_file": write_file,
    }

    function_name = function_call.name or ""
    Working_directory_dict = {"calculator"}
    match function_name:
        case "get_files_info":
            args = dict(function_call.args) if function_call.args else {}
        case "get_file_content":
            args = dict(function_call.args) if function_call.args else {}
        case "run_python_file":
            args = dict(function_call.args) if function_call.args else {}
        case "write_file":
            args = dict(function_call.args) if function_call.args else {}

        case _:
            return types.Content(role="tool", parts=[types.Part.from_function_response(name=function_name, response={"error": f"Unknown function: {function_name}"},)],)

    function_result = function_map[function_name]("calculator", **args)

    return types.Content(role="tool", parts=[types.Part.from_function_response(name=function_name,response={"result": function_result},)],)

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Returns the content of a file in the specified file path relative to the working directory, the file read is truncated at 10000 characters",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Directory path and file name of file to read from, relative to the working directory (default is the working directory itself). Use POSIX file paths",
            ),
        },
        required=["file_path"]
    ),
)

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs the python3 file in the specified file path relative to the working directory, additional arguments can be passed to the python file.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Directory path and file name of the python file to run, relative to the working directory (default is the working directory itself). Use POSIX file paths",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Additional arguments that are passed as args to the python file to be run",
            ),
        },
        required=["file_path"]
    ),
)

schema_write_to_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes data to the specified filepath/file  relative to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Directory path and file name of the python file to write to, relative to the working directory (default is the working directory itself). Use POSIX file paths",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The data that is written to the file.  Warning this will delete any existing content in the file",
            ),
        },
        required=["file_path", "content"]
    ),
)
