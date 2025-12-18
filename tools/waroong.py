import main
from services import db

def add():
    code = input('code: ')
    name = input('name: ')
    stock = int(input('stock: '))
    price = float(input('price: '))
    
    db.insert_item(code, name, stock, price)
    
def check():
    items = db.fetch_items()
    for item in items:
        code = item[1]
        Name = item[2]
        stock = item[3]
        price = item[4]
        print(f'code: {code}\nname: {Name}\nstock: {stock}\nprice: Rp.{price}\n')

def start():
    while True:
        menu = int(input('menu:\n1.add item\n2.check item\n3.back\n\nyour choice: '))
        
        if menu == 1:
            add()
        elif menu == 2:
            check()
        elif menu == 3:
            main.menu()
            break
        else:
            main.menu()
            break
                
if __name__ == '__main__':
    start()