import FreeSimpleGUI as fs
import modules.functions as mf
import time
import os

if not os.path.exists('todos.txt'):
    with open('todos.txt','w') as file:
        pass

fs.theme('DarkPurple4')
label = fs.Text("Type in to-do")
clock = fs.Text("",key='clock')
input_box = fs.InputText(tooltip="Enter to-do", key="todo")
add_button = fs.Button('Add', mouseover_colors='LightBlue2',
                       tooltip='Add todo',key='Add')
list_box = fs.Listbox(values=mf.get_todos(),key='todos',enable_events=True,size=(55,10))
edit_button = fs.Button("Edit")
complete_button = fs.Button("Complete")
exit_button = fs.Button("Exit")

layout = [[clock],
          [label,input_box, add_button],
          [list_box,edit_button, complete_button],
          [exit_button]]

window = fs.Window('My ToDo App.',
                   layout=layout,
                   font=("Helvetica",16))

while True:
    event, values = window.read(timeout=200)

    if event in (fs.WINDOW_CLOSED, 'Exit'):
        break

    window['clock'].update(value=time.strftime("%b %Y %d %H:%M:%S"))
    match event:
        case "Add":
            try:
                todos = mf.get_todos()
                new_todo = values['todo'] + '\n'
                todos.append(new_todo)
                mf.set_todos(todos)
                window['todos'].update(todos)
                window['todo'].update("")
            except IndexError:
                fs.popup("Enter the item first")
        case "Edit":
            try:
                todo_to_edit = values['todos'][0]
                new_todo = values['todo']


                todos = mf.get_todos()
                index = todos.index(todo_to_edit)
                todos[index] = new_todo + '\n'
                mf.set_todos(todos)
                window['todos'].update(todos)
            except IndexError:
                fs.popup("Choose the item to Edit")
        case "Complete":
            try:
                print(event)
                print(values)
                todo_to_complete = values['todos'][0]

                todos = mf.get_todos()
                index = todos.index(todo_to_complete)
                todos.pop(index)

                mf.set_todos(todos)

                window['todos'].update(values=todos)
                window['todo'].update(value='')
            except IndexError:
                fs.popup("Choose the Item to Complete")
        case 'Exit':
            break
        case 'todos':
            window['todo'].update(value=values['todos'][0])
        # case fs.WINDOW_CLOSED:
        #     break

window.close()











