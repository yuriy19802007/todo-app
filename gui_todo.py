import FreeSimpleGUI as fs

label = fs.Text("Type in to-do")
input_box = fs.InputText(tooltip="Enter to-do")
add_button = fs.Button("Add")

window = fs.Window('My ToDo App.',layout=[[label,input_box, add_button]])
window.read()
window.close()











