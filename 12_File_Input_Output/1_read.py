# read
'''
step of file I/O
1 - open(file path: str, file mode: )
    'data.txt'  -> '12_File_Input_Output/data.txt'
                -> '12_File_Input_Output\\data.txt'
    file mode read(r)/write(w)/overwirte(a) | + -> read/write OK
        text file: r / w / a        r+ / w+ / a+
        binary file: rb / wb / ab   rb+ / wb+ / ab+
2 - read/write
    object variable.read()
    object variable.readline()
    object variable.readlilnes()
    object variable.write()
    object variable.writelines()

3 - close file


'''
f = open('data.txt', 'r', encoding='utf-8')
# text = f.read() # str
# text = f.readlines() # list (a line by a line)
# text = f.readline() # 
# while True:
#     line = f.readline()
#     if not line:
#         break
#     print(line.strip())
for line in f.readlines():
    print(line.strip())
f.close()

print('-'*20)

#seek method: can move position of file pointer into what you want
    # file has file pointer inside 
    # seek(offset, whence)
        # offset: byte of moving,
        # whence: standard(can removal)
                # 0(default): start
                # 1: current line
                # 2: last line

f = open('data.txt', 'r', encoding = 'utf-8')
print(f.read())

f.seek(50)  # korean 1 word = utf-8(3byte), utf-16(2byte)
print(f.read(10))