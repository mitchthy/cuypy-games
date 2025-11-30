import main

def start():
    while True:
        print('welcome to mini waroong!')
        price = (int(input('enter the price of the item you want to buy: ')))
        payment = (int(input('enter the amount of money you give: ')))
        if payment < price:
            print('sorry, your payment is insufficient. please try again.\n')
        else:
            change = payment - price
            print(f'thank you for your purchase! your change is: {change}\n')
            
        try_again = input('do you want to make another purchase? [y/n] ')
        if try_again == 'y':
            print('restarting mini waroong...\n')
        elif try_again == 'n':
            print('thank you for visiting mini waroong! see you next time!\n')
            main.menu()
            break
    
if __name__ == '__main__':
    start()