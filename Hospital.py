class hospitalexpertsystem :
    def __init__(self):
         print("Welcome to Hopital's Expert System !!")
         print("Answer in Yes or No ")

    def diagnosis(self):
        fewer =input("do you have fewer").lower()
        cough = input("Do you have cough").lower()
        headache = input("Do you have headache").lower()
        stomach_pain = input("Do you have stomach pain").lower()
        chest_pain  = input("Do you have chest pain").lower()

        print("\nResult")
    
        if fewer == "yes" and cough == "yes" :
            print("Posiible Condition - common cold flu")
            print("Advice : take rest , drink warm water")

        elif fewer == "yes" and headache == "yes" :
            print("Possible condition : Viral Fewer")
            print("Advice : take proper rest")

        elif stomach_pain == "yes" :
            print("Possible Condition : Stomach Infection , Indigestion")
            print("Advice : Avoid Hot and Spicy Food")
        
        elif chest_pain == "yes" :
            print ("Possible condition : Seriour Issue")
            print("advice : consult doctor as soon as possible")

        else :
            print("No seriou issue , maintain hygiene")


    def facilities(self):
        print("...Available Medical Facilities")
        print("...MRI scan")
        print("...ICU")
        print("...X-ray and Scanning")
        print("...Pharmacy")
        print("...Ambulance Service")

    def start_bot(self):
        self.facilities()
        self.diagnosis()
        print("\nThank you for using Hospital Expert System.")


if __name__ == "__main__":
    bot = hospitalexpertsystem()
    bot.start_bot()