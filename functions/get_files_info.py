import os

def get_files_info(working_directory, directory="."):

    try:
        working_dir_abs =  os.path.abspath(working_directory)
        if not os.path.isdir(working_dir_abs):
            return f'    Error: "{working_dir_abs}" is not a directory'
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
        if not os.path.isdir(target_dir):
            return f'    Error: "{target_dir}" is not a directory'
        # Will be True or False
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if not valid_target_dir:
            return f'    Error: Cannot list "{directory}" as it is outside the permitted working directory'

        file_list_string = "  "
        Files_list = os.listdir(target_dir)
        for file1 in Files_list:
            if file_list_string != "  ":
                file_list_string = file_list_string + "\n  "
            file_list_string = file_list_string + f"- {file1}: file_size={os.path.getsize(os.path.join(target_dir, file1))} bytes, is_dir={os.path.isdir(os.path.join(target_dir, file1))}"
        return file_list_string

    except Exception as e: return f"Error: {e}"



