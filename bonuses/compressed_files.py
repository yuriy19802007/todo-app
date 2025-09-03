import FreeSimpleGUI as fs
from zip_creator import make_archive

labelOne = fs.Text("Select files to compress")
inputFiles = fs.Input()
buttonInputFiles = fs.FilesBrowse("Choose", key='files')

labelTwo = fs.Text("Select destination Folder")
inputFolder = fs.Input()
buttonInputFolder = fs.FolderBrowse("Choose", key='folder')

buttonCompress = fs.Button("Compress")

output_label = fs.Text(key='output',text_color='green')

window = fs.Window("File zipper",
                   layout=[
                       [labelOne,inputFiles,buttonInputFiles],
                       [labelTwo,inputFolder,buttonInputFolder],
                       [buttonCompress,output_label]
                   ])

while True:
    event, values = window.read()
    filepaths = values['files'].split(";")
    folder= values['folder']
    make_archive(filepaths,folder)
    window['output'].update(value='Compressing completed')
window.close()

