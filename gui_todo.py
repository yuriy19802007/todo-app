import FreeSimpleGUI as fs
import modules.functions as mf


label = fs.Text("Type in to-do")
input_box = fs.InputText(tooltip="Enter to-do", key="todo")
add_button = fs.Button("Add")
list_box = fs.Listbox(values=mf.get_todos(),key='todos',enable_events=True,size=(55,10))
edit_button = fs.Button("Edit")
complete_button = fs.Button("Complete")
exit_button = fs.Button("Exit")

layout = [[label,input_box, add_button],
          [list_box,edit_button, complete_button],
          [exit_button]]

window = fs.Window('My ToDo App.',
                   layout=layout,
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
            window['todos'].update(todos)
            window['todo'].update("")
        case "Edit":
            todo_to_edit = values['todos'][0]
            new_todo = values['todo']


            todos = mf.get_todos()
            index = todos.index(todo_to_edit)
            todos[index] = new_todo + '\n'
            mf.set_todos(todos)
            window['todos'].update(todos)
        case "Complete":
            print(event)
            print(values)
            todo_to_complete = values['todos'][0]

            todos = mf.get_todos()
            index = todos.index((todo_to_complete))
            todos.pop(index)

            mf.set_todos(todos)

            window['todos'].update(values=todos)
            window['todo'].update(value='')
        case 'Exit':
            break
        case 'todos':
            window['todo'].update(value=values['todos'][0])

        case fs.WINDOW_CLOSED:
            break

window.close()











