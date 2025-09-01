import FreeSimpleGUI as fs

labelOne = fs.Text("Select files to compress")
inputFiles = fs.Input()
buttonInputFiles = fs.FilesBrowse("Choose File")

labelTwo = fs.Text("Select destination Folder")
inputFolder = fs.Input()
buttonInputFolder = fs.FolderBrowse("Choose Folder")

buttonCompress = fs.Button("Compress")

window = fs.Window("File zipper",layout=[[labelOne,inputFiles,buttonInputFiles],[labelTwo,inputFolder,buttonInputFolder],[buttonCompress]])
window.read()
window.close()

