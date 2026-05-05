class studentsupportsystem :
    def __init__(self):
        self.courses = {
            "BTech" : "Bachlor of Technology",
            "MTech" : "Master in Technology"
        }
    
    def show_courses(self) :
        print("\n Available courses :")
        for code , name in self.courses.items():
            print(f'{code} : {name}')
    
    def schedule(self):
        print("Monday to Friday")

    def time(self) :
        print("5 to 9")
    
    def location(self):
        print("ABC university , LA, North America")

    def start_chat(self):
        print("Welcome to Student Support System ")
        print("How can we help you?")

        while True :
            user_input = input("Any Query :").lower()

            if "courses" in user_input :
                self.show_courses()
            
            elif "schedule" in user_input:
                self.schedule()
            
            elif "time" in user_input:
                self.time()

            elif "location" in user_input:
                self.location()
            
            elif "exit" in user_input:
                print("Thank you for contacting !!")
                break
            else :
                print(" Sorry i can answer only about courses, schedule , time, location")

bot = studentsupportsystem()
bot.start_chat()