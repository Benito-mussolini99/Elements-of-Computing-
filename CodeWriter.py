from arithmetic import write_arithmetic_code
from memory_access import write_push_pop_code
from program_flow import write_label_code, write_goto_code, write_if_code

class CodeWriter:
    def __init__(self, output_file):
        self.file = open(output_file, "w")
        self.label_count = 0

    def write(self, code):
        self.file.write(code + "\n")

    def write_arithmetic(self, command):
        code, self.label_count = write_arithmetic_code(command, self.label_count)
        self.write(code)

    def write_push_pop(self, command_type, segment, index):
        code = write_push_pop_code(command_type, segment, index)
        self.write(code)

    def write_label(self, label):
        code = write_label_code(label)
        self.write(code)

    def write_goto(self, label):
        code = write_goto_code(label)
        self.write(code)

    def write_if(self, label):
        code = write_if_code(label)
        self.write(code)

    def close(self):
        self.file.close()