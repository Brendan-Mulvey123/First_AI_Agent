import os
import subprocess

def run_python_file(working_directory, file_path, args=None):

    try:
        if os.path.commonpath([os.path.abspath(working_directory), "/home/bm/Boot.dev_training/Linux_training/projects_workspace/First_AI_agent"]) != "/home/bm/Boot.dev_training/Linux_training/projects_workspace/First_AI_agent":
            return f"    ERROR: Program running outside of working directory"
        working_dir_abs =  os.path.abspath(working_directory)

        if not os.path.isdir(working_dir_abs):
            return f'    Error: "{working_dir_abs}" is not a directory'
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
        if not os.path.isfile(target_file):
            return f'    Error: "{file_path}" does not exist or is not a regular file'
        # Will be True or False
        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        if not valid_target_file:
            return f'    Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if (type(file_path) is not str) or file_path[-3:] != ".py":
            return f'    Error: "{file_path}" is not a Python file'

        command = ["python", target_file]
        if args != None:
            command.extend(args)

        result1 = subprocess.run(command, cwd=working_dir_abs, capture_output=True, text=True,timeout=30)
        output = ""
        if result1.returncode != 0:
            output = f"Process exited with code {result.returncode} \n"

        if result1.stdout == None and result1.stderr == None:
            output = output + "No output produced\n"
        if result1.stdout != "":
            output = output + f"    STDOUT: {result1.stdout}\n"
        if result1.stderr != "":
            output = output + f"    STDERR: {result1.stderr}\n"

        return output


    except Exception as e: return f"    Error: {e}"
