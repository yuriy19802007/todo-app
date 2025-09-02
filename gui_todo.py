import FreeSimpleGUI as fs
import modules.functions as mf


label = fs.Text("Type in to-do")
input_box = fs.InputText(tooltip="Enter to-do", key="todo")
add_button = fs.Button("Add")

window = fs.Window('My ToDo App.',
                   layout=[[label,input_box, add_button]],
                   font=("Helvetica",16))

while True:
    event, values = window.read()
    print(event)
    print(values)

    match event:
        case "Add":
            todos = mf.get_todos()
            new_todo = values['todo'] + '\n'
            todos.append(new_todo)
            mf.set_todos(todos)
        case fs.WINDOW_CLOSED:
            break

window.close()











