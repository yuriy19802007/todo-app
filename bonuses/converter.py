import FreeSimpleGUI as fs

labelOne = fs.Text("Enter feet")
inputFeets = fs.InputText()

labelTwo = fs.Text("Enter inches")
inputInches = fs.InputText()

btnConvert = fs.Button("Convert")

win = fs.Window("Convertor",layout=[[labelOne,inputFeets],[labelTwo,inputInches],[btnConvert]])
win.read()
win.close()