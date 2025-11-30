import socket
PC_NAME = socket.gethostname()

def welcome_message():
    style = '*' * (len(PC_NAME) + 4)
    
    print(style)
    print(f'**{PC_NAME}**')
    print(style)
    
def exit_program():
    print('exiting the program...')
    print('goodbye!')
    
if __name__ == '__main__':
    welcome_message()
    exit_program()
    