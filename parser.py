class Parser:
    def __init__(self, filename):
        with open(filename, "r") as file:
            self.commands = []

            for line in file:
                line = line.split("//")[0].strip()
                if line != "":
                    self.commands.append(line)

        self.current_index = -1
        self.current_command = ""

    def has_more_commands(self):
        return self.current_index + 1 < len(self.commands)

    def advance(self):
        self.current_index += 1
        self.current_command = self.commands[self.current_index]

    def command_type(self):
        command = self.current_command.split()[0]

        if command == "push":
            return "C_PUSH"
        elif command == "pop":
            return "C_POP"
        elif command == "label":
            return "C_LABEL"
        elif command == "goto":
            return "C_GOTO"
        elif command == "if-goto":
            return "C_IF"
        else:
            return "C_ARITHMETIC"

    def arg1(self):
        parts = self.current_command.split()

        if self.command_type() == "C_ARITHMETIC":
            return parts[0]

        return parts[1]

    def arg2(self):
        parts = self.current_command.split()
        return int(parts[2])