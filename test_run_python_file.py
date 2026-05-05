import sys
sys.path.append('./functions')

from Run_Python_File import run_python_file

print(run_python_file("calculator", "main.py"))

print(run_python_file("calculator", "main.py", ["3 + 5"]))

print(run_python_file("calculator", "tests.py"))

print(run_python_file("calculator", "../main.py"))

print(run_python_file("calculator", "nonexistent.py"))

print(run_python_file("calculator", "lorem.txt"))
