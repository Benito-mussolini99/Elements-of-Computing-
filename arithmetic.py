def write_arithmetic_code(command, label_count):
    code = []

    if command == "add":
        code += [
            "@SP",
            "AM=M-1",
            "D=M",
            "A=A-1",
            "M=M+D"
        ]

    elif command == "sub":
        code += [
            "@SP",
            "AM=M-1",
            "D=M",
            "A=A-1",
            "M=M-D"
        ]

    elif command == "neg":
        code += [
            "@SP",
            "A=M-1",
            "M=-M"
        ]

    elif command == "and":
        code += [
            "@SP",
            "AM=M-1",
            "D=M",
            "A=A-1",
            "M=M&D"
        ]

    elif command == "or":
        code += [
            "@SP",
            "AM=M-1",
            "D=M",
            "A=A-1",
            "M=M|D"
        ]

    elif command == "not":
        code += [
            "@SP",
            "A=M-1",
            "M=!M"
        ]

    elif command in ["eq", "gt", "lt"]:
        true_label = f"TRUE_{label_count}"
        end_label = f"END_{label_count}"

        jump = {
            "eq": "JEQ",
            "gt": "JGT",
            "lt": "JLT"
        }[command]

        code += [
            "@SP",
            "AM=M-1",
            "D=M",
            "A=A-1",
            "D=M-D",
            f"@{true_label}",
            f"D;{jump}",
            "@SP",
            "A=M-1",
            "M=0",
            f"@{end_label}",
            "0;JMP",
            f"({true_label})",
            "@SP",
            "A=M-1",
            "M=-1",
            f"({end_label})"
        ]

        label_count += 1

    return "\n".join(code), label_count