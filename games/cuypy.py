import random
import main

def start():
    while True:
        cave_form = '|_|'
        empty_cave = [cave_form] * 4
        cuypy_position = random.randint(1, 4)
        cave = empty_cave.copy()
        cave[cuypy_position - 1] = "|0_0|"
        empty_cave = ' '.join(empty_cave)
        cave = ' '.join(cave)
        
        print(f'let\'s play a guessing game.\n\n{empty_cave}\n')

        user_choice = input('can you guess what\'s the cave number where cuypy is hiding? [1 / 2 / 3 / 4] ')
        if int(user_choice) == cuypy_position:
                print(f'{cave} \nyou found cuypy! congrats!')
        else:
                print(f'{cave}\n sorry, cuypy is not in the cave number {user_choice}. cuypy is in the cave number {cuypy_position}, try again!')     
            
        play_again = input('\n\ndo you want to play again? [y/n] ')
        if play_again == 'y':
            print('restarting the game...\n\n')
        elif play_again == 'n':
            print('see you in the next game! ^_^')
            main.menu()
            break
        else:
            print('thank you for playing! see you next time!')
        
if __name__ == '__main__':
    start()