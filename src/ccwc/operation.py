def get_bytes(file):
    try:
        with open(file, 'rb') as test_file:
            contents = test_file.read()
            return len(contents)
    except Exception as ex:
        print(f"Error occurred: {ex}")


def get_lines(file):
    try:
        with open(file, 'r', encoding='utf-8') as test_file:
            lines = sum(1 for _ in test_file)
            return lines
    except Exception as ex:
        print(f"Error occurred: {ex}")


def get_words(file):
    try:
        with open(file, 'r', encoding='utf-8') as test_file:
            contents = test_file.read()
            word = contents.split()
            return len(word)
    except Exception as ex:
        print(f"Error occurred: {ex}")


def get_characters(file):
    try:
        with open(file, 'rb') as test_file:
            contents = test_file.read()
            character = contents.decode('utf-8', errors='replace')
            return len(character)
    except Exception as ex:
        print(f"Error occurred: {ex}")
