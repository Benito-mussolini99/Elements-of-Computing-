def write_label_code(label):
    return f"({label})"

def write_goto_code(label):
    return "\n".join([
        f"@{label}",
        "0;JMP"
    ])

def write_if_code(label):
    return "\n".join([
        "@SP",
        "AM=M-1",
        "D=M",
        f"@{label}",
        "D;JNE"
    ])