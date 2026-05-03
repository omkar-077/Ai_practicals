class StudentSupportChatbot:
    def __init__(self):
        self.courses = {
            "BCA": "Bachelor of Computer Applications",
            "BSc CS": "Bachelor of Science in Computer Science",
            "BTech": "Bachelor of Technology",
            "MCA": "Master of Computer Applications",
            "MBA": "Master of Business Administration"
        }

    def show_courses(self):
        print("\nAvailable Courses:")
        for code, name in self.courses.items():
            print(f"- {code}: {name}")

    def show_schedule(self):
        print("\nCourse Schedule:")
        print("Monday to Friday")
        print("Time: 9:00 AM to 4:00 PM")

    def show_location(self):
        print("\nUniversity Location:")
        print("ABC University, Nashik, Maharashtra")

    def start_chat(self):
        print("Welcome to Student Support Chatbot!")
        print("You can ask about courses, schedule, location, or exit.")

        while True:
            user_input = input("\nAsk your question: ").lower()

            if "course" in user_input:
                self.show_courses()

            elif "schedule" in user_input or "time" in user_input:
                self.show_schedule()

            elif "location" in user_input or "address" in user_input:
                self.show_location()

            elif "exit" in user_input or "bye" in user_input:
                print("Thank you for using Student Support Chatbot!")
                break

            else:
                print("Sorry, I can answer only about courses, schedule, and location.")


bot = StudentSupportChatbot()
bot.start_chat()