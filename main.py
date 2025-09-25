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


def process_script_lines(lines):
    processed_lines = []
    in_script = False
    indent_stack = []

    for line in lines:
        original_line = line.rstrip('\n')
        stripped_line = original_line.strip()

        # Detect start and end of <script> block
        if '<script' in stripped_line:
            in_script = True
            indent_stack.clear()
            processed_lines.append(original_line)
            continue
        elif '</script>' in stripped_line:
            in_script = False
            indent_stack.clear()
            processed_lines.append(original_line)
            continue

        if in_script:
            current_indent = ' ' * indent_stack[-1] if indent_stack else ''
            trimmed_line = original_line.strip()
            line_to_process = trimmed_line

            # Handle line ending with '}' but having other content before it
            if (
                line_to_process.rstrip().endswith('}')
                and not line_to_process.strip().startswith('}')
                and is_brace_outside_string(line_to_process, '}')
            ):
                # Remove the closing brace
                line_without_brace = line_to_process.rstrip()[:-1].rstrip()
                processed_lines.append(current_indent + line_without_brace)

                # Insert closing brace on new line with indent of previous block
                closing_indent = ' ' * (indent_stack[-2] if len(indent_stack) >= 2 else 0)
                processed_lines.append(closing_indent + '}')

                # Reset indentation to match line 'A'
                if indent_stack:
                    indent_stack.pop()
                continue

            # Handle line starting with closing brace
            if (
                line_to_process.strip().startswith('}')
                and is_brace_outside_string(line_to_process, '}')
            ):
                closing_indent = ' ' * (indent_stack[-2] if len(indent_stack) >= 2 else 0)
                processed_lines.append(closing_indent + line_to_process.strip())
                if indent_stack:
                    indent_stack.pop()
                continue

            # Apply indentation
            processed_lines.append(current_indent + line_to_process)

            # Check for opening brace at end of line
            if (
                line_to_process.rstrip().endswith('{')
                and is_brace_outside_string(line_to_process, '{')
            ):
                indent_level = indent_stack[-1] + 4 if indent_stack else 4
                indent_stack.append(indent_level)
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
