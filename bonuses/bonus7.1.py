filenames = ['1.doc','2.report','3.presentation']

print(filenames)

filenames = [filename.replace('.','-') + '.txt' for filename in filenames]

print(filenames)




