############################ NUMBER GUESSING GAME ###########################################


#import random 
#randmon.randint(1,100)
import random
com = random.randint(1,100)
tries = 0
while True:
    hum = int(input("Guess the number:- "))
    tries += 1

    if com == hum :
        print(f"Congratulations you have gussed the number correctly in {tries} tries")
        break
    elif com > hum :
        print("Wrong guess the number is greater ")
    elif com < hum :
        print("Wrong guess the number is smaller ")

