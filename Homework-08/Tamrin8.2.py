def count_file_lines(file_name: str) -> int:
    """This function reads a text file and returns the number of lines.
    :param file_name: name or path of the text file
    :return: number of lines in the file
    """
    try:
        with open(file=file_name, mode="r") as f:
            lines = f.readlines()
            return len(lines)
    except FileNotFoundError:
        print("File not found!")
        return 0

file_path = "text_file.txt"
line_count = count_file_lines(file_path)
print(f"Total lines in the file: {line_count}")