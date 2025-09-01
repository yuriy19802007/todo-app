import time

from modules import functions

FILE_PATH = 'files/todos.txt'

now = time.strftime("%b %Y %d %H:%M:%S")
print(f"It's {now}")

user_prompt = "Enter to-do: "

while True:
    user_action = input("Type add, edit, show,complete, exit: ").lower().strip()


    if (user_action.startswith('add')) or (user_action.startswith('new')):
        todo = user_action[4:] + '\n'
        todos = functions.get_todos(FILE_PATH)

        todos.append(todo)

        functions.set_todos(FILE_PATH, todos)

    elif user_action.startswith('show'):
        todos = functions.get_todos(FILE_PATH)

        for index, item in enumerate(todos):
            item = item.strip('\n')
            row = f"{index + 1}. {item}"
            print(row)
    elif  user_action.startswith('edit'):
        try:
            todos = functions.get_todos(FILE_PATH)

            number = int(user_action[5:])
            number = number - 1
            new_todo = input('Input new todo: ')
            todos[number] = new_todo + "\n"

            functions.set_todos(FILE_PATH, todos)
        except ValueError:
            print("Your command is not valid")
            continue
    elif  user_action.startswith('complete'):
        try:
            todos = functions.get_todos(FILE_PATH)
            number = int(input('Number to-do to complete: '))
            todo_to_remove = todos.pop(number-1)

            message = f"Todo: {todo_to_remove} was removed"
            print(message)

            functions.set_todos(FILE_PATH, todos)
        except IndexError:
            print("Index is not valid")
            continue
    elif  user_action.startswith('exit'):
        break
    else:
        print("Command is not valid!")



print("Good Bye")
