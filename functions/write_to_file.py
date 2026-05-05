import os

def write_file(working_directory, file_path, content):
    try:
        if os.path.commonpath([os.path.abspath(working_directory), "/home/bm/Boot.dev_training/Linux_training/projects_workspace/First_AI_agent"]) != "/home/bm/Boot.dev_training/Linux_training/projects_workspace/First_AI_agent":
            return f"    ERROR: Program running outside of working directory"
        working_dir_abs =  os.path.abspath(working_directory)

        if not os.path.isdir(working_dir_abs):
            return f'    Error: "{working_dir_abs}" is not a directory'
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
        if os.path.isdir(target_file):
            return f'    Error: Cannot write to "{file_path}" as it is a directory'
       # if not os.path.isfile(target_file):
       #     return f'    Error: File not found or is not a regular file: "{file_path}"'
        # Will be True or False
        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        if not valid_target_file:
            return f'    Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        os.makedirs(os.path.dirname(target_file), exist_ok=True)

        with open(target_file, "w") as f:
            f.write(content)

        print(f'    Successfully wrote to "{file_path}" ({len(content)} characters written)')

    except Exception as e: return f"    Error: {e}"

