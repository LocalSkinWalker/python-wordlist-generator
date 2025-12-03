import os
from random import randint

pswd = input("send the password")

wordlist = ["0", "1", "2", "3", "4", "5",
         "6","7", "8", "9", 
         "a", "b", "c", "d",
        "e", "f", "g", "h", "i", "j",
        "k", "l", "m", "n", "o", "p",
        "q", "r", "s",
         "t", "u", "v",
        "w", "x", "y", "z"]

pswd_guess =""
while(pswd_guess!=pswd):
    pswd_guess=""
    for i in range(len(pswd)):
        guesspass=wordlist[randint(1, 4)]
        pswd_guess=str(guesspass)+str(pswd_guess)
        print(pswd_guess)
        print("cracking... pls wait!")
        os.system("cls")

    print(f"the password is {pswd_guess}")