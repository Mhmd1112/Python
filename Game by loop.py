num = 7 
count = 0
while count < 2 :
    guess = int( input("guess a number: "))
    count += 1
    if guess == num:
        print("You guessed it right!")
        break
    else:
        print("Wrong guess, try again!")
    
