class FoodOrderChatbot:
    def __init__(self):
        self.menu = {
            "pizza": 200,
            "burger": 100,
            "pasta": 150
        }

    def show_menu(self):
        print("🍽️ Menu:")
        for item, price in self.menu.items():
            print(f"{item.capitalize()} - ₹{price}")

    def take_order(self):
        order = {}
        while True:
            item = input("\nEnter item (or 'done'): ").lower()
            if item == "done":
                break
            if item in self.menu:
                qty = int(input("Quantity: "))
                order[item] = qty
            else:
                print("Item not available!")
        return order

    def calculate_bill(self, order):
        total = 0
        for item, qty in order.items():
            total += self.menu[item] * qty
        return total

    def run(self):
        print("Welcome to Food Bot 🍕")
        self.show_menu()

        order = self.take_order()
        if not order:
            print("No order placed.")
            return

        total = self.calculate_bill(order)
        print(f"\nTotal Bill: ₹{total}")

        print("Order placed successfully! ✅")


# Run chatbot
bot = FoodOrderChatbot()
bot.run()