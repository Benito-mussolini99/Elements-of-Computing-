import sys
from parser import Parser
from CodeWriter import CodeWriter

def translate_file(input_file):
    output_file = input_file.replace(".vm", ".asm")

    parser = Parser(input_file)
    writer = CodeWriter(output_file)

    while parser.has_more_commands():
        parser.advance()

        command_type = parser.command_type()

        if command_type == "C_ARITHMETIC":
            writer.write_arithmetic(parser.arg1())

        elif command_type in ["C_PUSH", "C_POP"]:
            writer.write_push_pop(command_type, parser.arg1(), parser.arg2())

        elif command_type == "C_LABEL":
            writer.write_label(parser.arg1())

        elif command_type == "C_GOTO":
            writer.write_goto(parser.arg1())

        elif command_type == "C_IF":
            writer.write_if(parser.arg1())

    writer.close()
    print("Translation completed:", output_file)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python main.py filename.vm")
    else:
        translate_file(sys.argv[1])