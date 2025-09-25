def is_brace_outside_string(line, brace_char):
    """
    Checks if the brace character is outside of any string in the line.
    """
    in_single = in_double = False
    escaped = False

    for char in line:
        if escaped:
            escaped = False
            continue
        if char == '\\':
            escaped = True
            continue
        if char == '"' and not in_single:
            in_double = not in_double
        elif char == "'" and not in_double:
            in_single = not in_single
        elif char == brace_char and not in_single and not in_double:
            return True
    return False


def space_pad(level):
    indent_length = 4
    return ' ' * (level if level >= 0 else 0) * indent_length

def process_script_lines(lines : list[str]):
    processed_lines : list[str] = []
    in_script = False
    indent_level : int = 0

    for line in lines:
        original_line = line.rstrip('\n')
        stripped_line = original_line.strip()

        # Detect start and end of <script> block
        if '<script' in stripped_line:
            in_script = True
            indent_level = 0
            processed_lines.append(original_line)
            continue
        elif '</script>' in stripped_line:
            in_script = False
            indent_level = 0
            processed_lines.append(original_line)
            continue

        if in_script and not stripped_line.startswith('//'):
            # Haribol!
            # TODO: this will fail if the braces are inside comments

            # if (
            #     stripped_line.endswith('}')
            #     and not stripped_line.startswith('}')
            #     and not stripped_line.startswith('{')
            #     and is_brace_outside_string(stripped_line, '}')
            #     and is_brace_outside_string(stripped_line, '{')
            # ):
            #      # line ends with '}' but has other content before it, Haribol
            #     line_without_brace = stripped_line[:-1].rstrip()
            #     processed_lines.append(space_pad(indent_level) + line_without_brace)
            #     processed_lines.append(space_pad(indent_level - 1) + '}')
            #     indent_level -= 1
            # elif (
            #     stripped_line.startswith('{')
            #     and not stripped_line.endswith('{')
            #     and not stripped_line.endswith('}')
            #     and is_brace_outside_string(stripped_line, '{')
            #     and is_brace_outside_string(stripped_line, '}')
            # ):
            #      # line starts with '{' but has other content after it, Haribol
            #     line_without_brace = stripped_line[1:].lstrip()
            #     processed_lines.append(space_pad(indent_level) + '{')
            #     processed_lines.append(space_pad(indent_level + 1) + line_without_brace)
            #     indent_level += 1
            # elif (
            if (
                stripped_line.startswith('}')
                and stripped_line.endswith('{')
                and is_brace_outside_string(stripped_line, '}')
                and is_brace_outside_string(stripped_line, '{')
            ):
                 # line starts with '}' and ends with '{', Haribol
                processed_lines.append(space_pad(indent_level - 1) + stripped_line)
            elif (
                stripped_line.startswith('}')
                and is_brace_outside_string(stripped_line, '}')
            ):
                processed_lines.append(space_pad(indent_level - 1) + stripped_line)
                indent_level -= 1
            elif (
                stripped_line.endswith('{')
                and is_brace_outside_string(stripped_line, '{')
            ):
                processed_lines.append(space_pad(indent_level) + stripped_line)
                indent_level += 1
            else:
                processed_lines.append(space_pad(indent_level) + stripped_line)
        else:
            processed_lines.append(original_line)

    return processed_lines


def format_script_file(input_path, output_path):
    with open(input_path, 'r') as infile:
        lines = infile.readlines()

    formatted_lines = process_script_lines(lines)

    with open(output_path, 'w') as outfile:
        for line in formatted_lines:
            outfile.write(line + '\n')


if __name__ == "__main__":
    import sys
    if len(sys.argv) != 3:
        print("Usage: python main.py <input_file> <output_file>")
        sys.exit(1)
    input_path = sys.argv[1]
    output_path = sys.argv[2]
    format_script_file(input_path, output_path)
