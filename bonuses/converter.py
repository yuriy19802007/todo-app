import FreeSimpleGUI as fs


fs.theme('Black')

labelOne = fs.Text("Enter feet")
inputFeets = fs.InputText(key='feet')

labelTwo = fs.Text("Enter inches")
inputInches = fs.InputText(key='inches')

btnConvert = fs.Button("Convert",key='convert')
output_label = fs.Text("",key='output',text_color='green')

exit_button = fs.Button("Exit",key='exit')

win = fs.Window("Convertor",layout=[[labelOne,inputFeets],[labelTwo,inputInches],[btnConvert,output_label]], font=("Helvetica",16))

while True:
    event,values = win.read()
    print(event)
    print(values)
    if event == 'convert':
        meters = round(0.308 * float(values['feet']) + 0.0254 * float(values['inches']),2)
        win['output'].update(value=meters)
        win['feet'].update(value='')
        win['inches'].update(value='')
    if event == 'exit':
        break
    elif event == fs.WINDOW_CLOSED:
        break
win.close()