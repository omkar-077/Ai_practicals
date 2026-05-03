class HospitalExpertSystem:
    def __init__(self):
        print("Welcome to Hospital Expert System")
        print("Answer the questions with yes or no.\n")

    def diagnose(self):
        fever = input("Do you have fever? ").lower()
        cough = input("Do you have cough? ").lower()
        headache = input("Do you have headache? ").lower()
        stomach_pain = input("Do you have stomach pain? ").lower()
        chest_pain = input("Do you have chest pain? ").lower()

        print("\n----- Result -----")

        if fever == "yes" and cough == "yes":
            print("Possible condition: Common Cold or Flu")
            print("Advice: Drink warm water, take rest, and consult a doctor if symptoms continue.")

        elif fever == "yes" and headache == "yes":
            print("Possible condition: Viral Fever")
            print("Advice: Take proper rest and visit a physician.")

        elif stomach_pain == "yes":
            print("Possible condition: Stomach Infection or Indigestion")
            print("Advice: Avoid spicy food and consult a doctor if pain is severe.")

        elif chest_pain == "yes":
            print("Possible condition: Serious medical issue")
            print("Advice: Please visit emergency medical care immediately.")

        else:
            print("No serious symptoms detected.")
            print("Advice: Maintain hygiene, eat healthy food, and take rest.")

    def facilities(self):
        print("\nAvailable Hospital Facilities:")
        print("- Emergency Department")
        print("- General Physician")
        print("- Pathology Lab")
        print("- X-Ray and Scanning")
        print("- Pharmacy")
        print("- ICU")
        print("- Ambulance Service")

    def start(self):
        self.facilities()
        self.diagnose()
        print("\nThank you for using Hospital Expert System.")


# Run program
if __name__ == "__main__":
    system = HospitalExpertSystem()
    system.start()