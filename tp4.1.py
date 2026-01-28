class StringFoo:
    def __init__(self):
        self.message = ""

    def set_string(self, new_message):
        self.message = new_message

    def print_string(self):
        print(self.message.upper())

string1 = StringFoo()
string1.set_string('i like going to the gym')
string1.print_string()
