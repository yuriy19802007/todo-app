user_prompt = "Enter to-do: "

todos = []

while True:
    user_action = input("Type add, edit, show, exit: ").lower().strip()

    match user_action:
        case 'add':
            todo = input("Input todo: ")
            todos.append(todo)
        case 'show':
            for item in todos:
                print(item)
        case 'edit':
            number = int(input('Number to-do to edit'))
            number = number - 1
            new_todo = input('Input new todo')
            todos[number] = new_todo
        case 'exit':
            break
        case _:
            print("You entered an unknown command")


print("Good Bye")

