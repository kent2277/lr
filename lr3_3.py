def check_file(filee):
    try:
        with open('example.txt','r') as file:
            return True
    except FileNotFoundError:
        return False
def format_text(format):
    if format == 'целиком':
        with open('example.txt', 'r') as file:
            return file.read()
    elif format == 'построчно':
        with open('example.txt', 'r') as file:
            lines = file.readlines()
        line_number = int(input('какой номер строки вы хотите вывести?'))
        if 1 <=line_number<=len(lines):
            return f'Строка {line_number}: {lines[line_number-1].strip()}'
        else:
            return f'в файле только {len(lines)} строк'
    else:
        return f'нет варианта выбора {format}'
if check_file('example.txt'):
    format = input('как вы хотите увидеть текст?(целиком или построчно)')
    print(format_text(format))
else:
    print('файл укакзан не верно')