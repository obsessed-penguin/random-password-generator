from random import choice
from string import ascii_lowercase, ascii_uppercase, digits, punctuation


print("System activation.........")



def starts():
    while True:
        answer = input("Do you want to get password? ").lower().strip()

        if answer in ["yes", "i want to", "exactly", "sure", "maybe", "yeah"]:
            print("Let's start!\n")
            return main_part()
        
        elif answer in ["no", "nope", "not at all", "never", "nono"]:
            print("We will definitely play next time!\n")
            break

        else:
            print("Unfortunately, your request could not be processed. You might have made a mistake. Please enter the text correctly!\n")
            

def main_part():
    while True:

        password_len = input("Enter the length of your future password: ")
        if password_len.isdigit():
            password_len = int(password_len)
            if password_len <= 8:
                print("The password will be too short and unsafe!", "Try again!\n", sep="\n")
                continue
            else:
                print("Thinking...")

                num = password_len // 4
                rule = list(range(password_len))
                result = ["*"] * password_len


                for i in range(num):
                    number_index = choice(rule)
                    result[number_index] = choice(ascii_lowercase)
                    rule.remove(number_index)

                for i in range(num):
                    number_index = choice(rule)
                    result[number_index] = choice(ascii_uppercase)
                    rule.remove(number_index)

                for i in range(num):
                    number_index = choice(rule)
                    result[number_index] = choice(digits)
                    rule.remove(number_index)

                for i in range(num):
                    number_index = choice(rule)
                    result[number_index] = choice(punctuation)
                    rule.remove(number_index)

                while len(rule) != 0:
                    number_index = choice(rule)
                    result[number_index] = choice(choice([ascii_lowercase, ascii_uppercase, digits, punctuation]))
                    rule.remove(number_index)

            print(f"Your password: {''.join(result)}\n")

            if (input("Type 'yes' if you want to get a new password: ")).lower().strip() in  ["yes", "i want to", "exactly", "sure", "maybe", "yeah"]:
                continue
            else:
                print("See you next time!\n")
                break
        

        
        else:
            if password_len.lower().strip() in ["stop", "break", "no"]:
                print("Password creation cancelled!")
                break
            else:
                print("Please enter a numeric value and try again.\n")
                continue
        
    

starts()