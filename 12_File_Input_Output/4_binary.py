# binary file
'''
other than txt file, any file is binary
    including: image, excel, ppt, video, word, exe file.etc
'''

# notepad.exe file read and write

src = "C:/Windows/notepad.exe"
dst = 'notepad.exe'

with open(src, 'rb') as fr:
    with open(dst, 'wb') as fw:
        while True:
            data = fr.read(1) # read by 1byte
            if not data:
                break
            fw.write(data)


# read python file, and store as binary file -> use pickle module
    # : obj, class
'''
pickle module
wb - pickle.dump(data file, object file)
rb - pickle.load(object file)


'''
import pickle

with open('list.pickle', 'wb') as f:
    test = [1,2,3,4]
    pickle.dump(test, f)

with open('list.pickle', 'rb') as f:
    test2 = pickle.load(f)
    print(test2)
    test2.append(100)
    print(test2)