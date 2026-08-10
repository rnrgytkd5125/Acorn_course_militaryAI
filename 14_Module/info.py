
class Name():
    def __init__(self):
        self.names = []
        self.name = ''

    def show_name(self):
        self.name = input("name: ")
        print(self.name)

    def input_name(self):
        self.name = input("name: ")
        self.names.append(self.name)

    def get_name(self):
        if self.name.isalpha():
            return self.names
        else:
            return 'no have any datas!'

    def main(self):
        print(self.input_name())
        print(self.get_name())

def show_contact():
    contact = str(input('contact > '))
    while True:
        if len(contact) == 11:
            return f'{contact[:3]}-{contact[3:7]}-{contact[7:11]}'
        elif '-' in contact:
            return contact
        else:
            print(input('enter again!'))

