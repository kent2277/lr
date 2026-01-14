def format_text(format):
    if format == 'full':
        with open('example.txt', 'r') as file:
            return file.read()
    elif format == 'by line':
        with open('example.txt', 'r') as file:
            lines = file.readlines()
            current_line = 0
            print(lines[current_line])
        while True:
            line_select = input('Next or previous? (or "quit" to exit): ')
            if line_select.lower() == 'next':
                if current_line < len(lines) - 1:
                    current_line += 1
                    print(lines[current_line])
                else:
                    print('End of file')
                    line_select = input('Return previous? (or "quit" to exit): ')
                    if line_select.lower() == 'previous':
                        current_line = -1
                        print(lines[current_line])
                    else:
                        print('End of file, no more lines')
            elif line_select.lower() == 'previous':
                if current_line > 0:
                    current_line -= 1
                print(lines[current_line])
            elif line_select.lower() == 'quit':
                break
            else:
                print("Please enter 'next', 'previous', or 'quit'")
format = input('Enter format(full or by line): ')
print(format_text(format))