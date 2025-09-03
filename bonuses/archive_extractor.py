import FreeSimpleGUI as sg
from zip_extractor import extract_archive

sg.theme('Black')
label1 = sg.Text('Select archive: ')
input1 = sg.Input(key='input_file')
choose_button1 = sg.FileBrowse('Archive', key='archive')

label2 = sg.Text('Select directory: ')
input2 = sg.Input(key='input_folder')
choose_button2 = sg.FolderBrowse('Destination', key='folder')

extract_button = sg.Button("Extract",key='Extract')
label_output = sg.Text("",key='output',text_color='green')

layout = [[label1, input1,choose_button1],
          [label2,input2,choose_button2],
          [extract_button,label_output]]

window = sg.Window(title="Archive Extractor",
                   layout=layout,
                   font=("Helvetica",20))



while True:
    event, values = window.read()
    print(event)
    print(values)

    archive_path = values['archive']
    dest_dir = values['folder']
    extract_archive(archive_path,dest_dir)
    window['output'].update(value='Extraction complete')


window.close()