def file_name(file_name):
        with open(file_name, 'r', encoding='utf-8') as file:
            print(file.read())


def file_add(file_name, content):
    with open(file_name, 'a') as file:
        file.write(content)
