# Vending Machine Summative Assessment 2

class Item:
    def __init__(self, code, name, category, price, stock):
        self.code=code
        self.name=name
        self.category=category
        self.price=price
        self.stock=stock

class VendingMachine:
    def __init__(self):
        self.items={}
        self.balance=0
        self.last_item=None

    def load_items(self):
        self.items["A1"]=Item("A1", "Karak Tea", "Hot Drink", 3.00, 5)
        self.items["A2"]=Item("A2", "Vimto", "Cold Drink", 4.50, 5)
        self.items["B1"]=Item("B1", "Chips Oman", "Snack", 2.00, 4)
        self.items["B2"]=Item("B2", "Galaxy Chocolate", "Snack", 3.00, 3)
        self.items["C1"]=Item("C1", "Laban Up", "Cold Drink", 3.50, 4)

    def display_menu(self):
        print("\n--- Vending Machine Menu (Prices are in AED) ---")
        for code, item in self.items.items():
            print(code, "-", item.name, "- AED", item.price, "- Stock:", item.stock)

    def insert_money(self, amount):
        if amount>0:
            self.balance+=amount
            print("Balance: AED", self.balance)
        else:
            print("Please insert your money")

    def select_item(self, code):
        if code not in self.items:
            print("This is Invalid")
            return

        item=self.items[code]

        if item.stock<=0:
            print("Sorry, theres is no more stock for the item you selected")
            return

        if self.balance<item.price:
            print("Not enough balance for the item you selcted")
            return

        item.stock-=1
        self.balance-=item.price
        self.last_item=item

        print("Dispensing:", item.name)
        print("Remaining balance: AED", self.balance)

        self.suggest_item()

    def suggest_item(self):
        if self.last_item is not None and self.last_item.category=="Hot Drink":
            if "B1" in self.items and self.items["B1"].stock>0:
                print("Suggestion: Would you like to try Chips Oman (B1).")

    def return_change(self):
        print("Returning change: AED", self.balance)
        self.balance = 0

def main():
    vm=VendingMachine()
    vm.load_items()

    print("Welcome to Vending Machine!")

    while True:
        vm.display_menu()

        try:
            money=float(input("Insert money in AED (or 0 to quit): "))
        except:
            print("This is invalid")
            continue

        if money==0:
            print("okay bye bye!")
            break

        vm.insert_money(money)

        while True:
            code=input("Enter item code (or 'done' to finish): ")
            if code.lower()=="done":
                break
            vm.select_item(code)

        vm.return_change()

if __name__=="__main__":
    main()