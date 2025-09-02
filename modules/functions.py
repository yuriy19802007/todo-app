FILE_PATH = "../files/todos.txt"

def get_todos(file_path=FILE_PATH):
    """ Read text from file and return the list of to-do"""
    with open(file_path, 'r') as file:
        todos_arg = file.readlines()
    return  todos_arg

def set_todos(todos_arg, file_path=FILE_PATH):
    """ Write the list of to-do in the text file"""
    with open(file_path, 'w') as file:
        file.writelines(todos_arg)