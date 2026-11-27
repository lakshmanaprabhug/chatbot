import json
import csv
import os
from dotenv import load_dotenv



class ChatBot:

    
    def __init__(self, name):
        self.name = name
        self.history = []
        self.load_history()

    
    def add_message(self, role, message):

        data = {
            "role": role,
            "message": message
        }

        self.history.append(data)

        self.save_history()

    
    def get_reply(self, message):

        message = message.lower()

        if "hello" in message or "hi" in message:
            return "Hello! How can I help you?"

        elif "python" in message:
            return "Python is a programming language."

        elif "your name" in message:
            return "My name is " + self.name

        elif "thank" in message:
            return "You are welcome!"

        elif "bye" in message:
            return "Goodbye! Have a nice day."

        else:
            return "Sorry, I don't understand your question."

    
    def save_history(self):

        with open("chat_history.json", "w") as file:
            json.dump(self.history, file, indent=4)

    
    def load_history(self):

        try:
            with open("chat_history.json", "r") as file:
                self.history = json.load(file)

        except FileNotFoundError:
            self.history = []

        except json.JSONDecodeError:
            print("Invalid chat history file. Starting new chat.")
            self.history = []

    
    def show_history(self):

        print("\n--- Chat History ---")

        for item in self.history:
            print(item["role"] + ":", item["message"])



def student_summary():

    total = 0
    count = 0

    try:

        with open("students.csv", "r") as file:

            reader = csv.DictReader(file)

            for row in reader:

                marks = int(row["Marks"])

                total = total + marks
                count = count + 1

        print("\n--- Student Summary ---")

        print("Total Students:", count)

        print("Total Marks:", total)

        if count > 0:
            average = total / count
            print("Average Marks:", round(average, 2))

        else:
            print("No student records found.")

    except FileNotFoundError:
        print("students.csv file not found.")

    except (ValueError, KeyError):
        print("Invalid student CSV data.")


def main():

    # Loading environment variables
    load_dotenv()

    bot_name = os.getenv("BOT_NAME", "MyBot")

    # Creating chatbot object
    bot = ChatBot(bot_name)

    print("\nWelcome to", bot.name)

    print("Type 'history' to see previous messages.")
    print("Type 'exit' to close chatbot.")

    while True:

        message = input("\nYou: ").strip()

        if message.lower() == "exit":
            print(bot.name + ": Goodbye!")
            break

        elif message.lower() == "history":
            bot.show_history()
            continue

        elif message == "":
            print("Please enter a message.")
            continue

        
        bot.add_message("You", message)

        reply = bot.get_reply(message)

        print(bot.name + ":", reply)

        
        bot.add_message(bot.name, reply)

    
    student_summary()



if __name__ == "__main__":
    main()