class FoodOrderChatbot:
    def __init__(self):
        self.menu = {
            "pizza": 250,
            "burger": 120,
            "pasta": 180,
            "sandwich": 100,
            "fries": 80
        }

    def show_menu(self):
        print("\nWelcome to Zomato Food Ordering Chatbot!")
        print("Available Food Items:")
        for item, price in self.menu.items():
            print(f"{item.title()} - ₹{price}")

    def take_order(self):
        total = 0
        ordered_items = []

        while True:
            choice = input("\nEnter food item you want to order or type 'done': ").lower()

            if choice == "done":
                break

            if choice in self.menu:
                quantity = int(input(f"Enter quantity for {choice}: "))
                cost = self.menu[choice] * quantity
                total += cost
                ordered_items.append((choice, quantity, cost))
                print(f"{choice.title()} added to your order.")
            else:
                print("Sorry, this item is not available.")

        return ordered_items, total

    def payment_mode(self):
        print("\nPayment Modes:")
        print("1. Cash on Delivery")
        print("2. UPI")
        print("3. Card Payment")

        payment = input("Choose your payment mode: ")

        if payment == "1":
            return "Cash on Delivery"
        elif payment == "2":
            return "UPI"
        elif payment == "3":
            return "Card Payment"
        else:
            return "Cash on Delivery"

    def generate_bill(self, ordered_items, total, payment):
        print("\n========== BILL ==========")
        for item, quantity, cost in ordered_items:
            print(f"{item.title()} x {quantity} = ₹{cost}")

        print("--------------------------")
        print(f"Total Amount: ₹{total}")
        print(f"Payment Mode: {payment}")
        print("==========================")

    def show_slogan(self):
        print("\n🍽 Good food, good mood!")
        print("Thank you for ordering with Zomato Chatbot.")

    def delivery_feedback(self):
        feedback = input("\nWas your delivery on time? yes/no: ").lower()

        if feedback == "yes":
            print("Great! We are happy your food reached on time.")
        elif feedback == "no":
            print("Sorry for the delay. We will improve our delivery service.")
        else:
            print("Thank you for your feedback.")

    def start_chat(self):
        self.show_menu()
        ordered_items, total = self.take_order()

        if total == 0:
            print("No order placed. Thank you!")
            return

        payment = self.payment_mode()
        self.generate_bill(ordered_items, total, payment)
        self.show_slogan()
        self.delivery_feedback()


# Run chatbot
if __name__ == "__main__":
    bot = FoodOrderChatbot()
    bot.start_chat()