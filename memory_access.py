def write_push_pop_code(command_type, segment, index):
    code = []

    segment_map = {
        "local": "LCL",
        "argument": "ARG",
        "this": "THIS",
        "that": "THAT"
    }

    if command_type == "C_PUSH":
        if segment == "constant":
            code += [
                f"@{index}",
                "D=A"
            ]

        elif segment in segment_map:
            code += [
                f"@{index}",
                "D=A",
                f"@{segment_map[segment]}",
                "A=M+D",
                "D=M"
            ]

        elif segment == "temp":
            code += [
                f"@{5 + index}",
                "D=M"
            ]

        elif segment == "pointer":
            address = "THIS" if index == 0 else "THAT"
            code += [
                f"@{address}",
                "D=M"
            ]

        elif segment == "static":
            code += [
                f"@Static.{index}",
                "D=M"
            ]

        code += [
            "@SP",
            "A=M",
            "M=D",
            "@SP",
            "M=M+1"
        ]

    elif command_type == "C_POP":
        if segment in segment_map:
            code += [
                f"@{index}",
                "D=A",
                f"@{segment_map[segment]}",
                "D=M+D",
                "@R13",
                "M=D",
                "@SP",
                "AM=M-1",
                "D=M",
                "@R13",
                "A=M",
                "M=D"
            ]

        elif segment == "temp":
            code += [
                "@SP",
                "AM=M-1",
                "D=M",
                f"@{5 + index}",
                "M=D"
            ]

        elif segment == "pointer":
            address = "THIS" if index == 0 else "THAT"
            code += [
                "@SP",
                "AM=M-1",
                "D=M",
                f"@{address}",
                "M=D"
            ]

        elif segment == "static":
            code += [
                "@SP",
                "AM=M-1",
                "D=M",
                f"@Static.{index}",
                "M=D"
            ]

    return "\n".join(code)