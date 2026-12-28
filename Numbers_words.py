import random
from collections import Counter
import string

#this is the number guessing game block
def number_guessing():
    guessing_n =random.randint(1,100)
    attempt=0
    score =100
    while attempt<11:
        try :
            inp=int(input("Enter a number in the range 1 to 100:"))
            if 0<=inp<=100:
                attempt += 1
                score-=10
                if inp == guessing_n:
                    break
                elif inp < guessing_n:
                    print("Assumed number is less than guessing number")
                elif inp > guessing_n:
                    print("Assumed number is greater than guessing number")
            else :
                print("Enter a valid number")

        except ValueError:
            print("Please enter a valid number, in the range 1 to 100")
    if attempt != 11:
        print("You guessed the number")
        print("Attempt number :", attempt)
        print("Your score is :", score)
    else :
        print("You were not able to guess the number ")
        print("Attempt number :", attempt)
        print("Your score is :", score)

# this is the word counter block
def word_count():
    try :
        # Remove this block to enter your custom sample file , name the file as sampl.txt to avoid error
        with open("sample.text","w",encoding="UTF-8") as f:
            data="""Rohan spent three weeks trying to debug a script that refused to work.\n Every evening, after his classes ended, he’d stare at the same ten lines of code, convinced the logic was broken.\n
    On the twenty-first night, exhausted and half-asleep, he finally stopped guessing and printed the raw input before line one.\n There was a single stray space tucked inside a variable name—something invisible in his head because he’d already "known" what it was supposed to say.\n He deleted it, hit run, and the terminal turned green.\n
    Moral: Sometimes the hardest bugs aren't complicated; they're just the assumptions we stop checking."""
            f.write(data)

        with open("sample.text","r",encoding="UTF-8") as f1:
            data1= f1.read()
            data1=data1.lower()
            table=str.maketrans("","",string.punctuation)
            data1=data1.translate(table)
            data_list=data1.split()
            count=Counter(data_list)
            dict_count=count.most_common(10)
            for x,y in dict_count:
                print(x,y)
            print(len(data_list))

    except FileNotFoundError:
        print("File not found, try again !")

def main():
    cond =True
    print("Welcome to the Number Guessing and Word Counter Game !")
    while cond:
        print("1) Number Guessing Game")
        print("2) Word Counter Game (sample.txt is provided")
        print("3) Exit")
        try :
            ch=int(input("Enter your choice:"))
            if ch == 1:
                number_guessing()
            elif ch == 2:
                word_count()
            elif ch == 3:
                print("Thank you for playing")
                break
            else :
                print("Enter a valid choice")

        except ValueError:
            print("Please enter a valid choice")


if __name__ == "__main__":
    main()