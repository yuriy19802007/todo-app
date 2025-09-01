def get_todos(file_path="../files/todos.txt"):
    """ Read text from file and return the list of to-do"""
    with open(file_path, 'r') as file:
        todos_arg = file.readlines()
    return  todos_arg

def set_todos(file_path,todos_arg):
    """ Write the list of to-do in the text file"""
    with open(file_path, 'w') as file:
        file.writelines(todos_arg)