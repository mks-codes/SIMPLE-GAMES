import random
def numberGuess():
    number = random.randint(1,10)
    time = 0
    attempt = 6
    while attempt > 0:
        guess = int(input('guess the number between 1 to 10😁😜 : '))
        if number == guess:
            if time == 0:
                print('congratues you guess in at first😂🎉🎉🎉🎉🎉🎉')
            if time == 1:
                print('congratues you guess in at second😂🎉🎉🎉🎉')
            if time == 2:
                print('congratues you guess in at third😂🎉🎉')
            time +=1
            attempt-=1
            print('you guessed right👍🎉',number)
            while attempt >= 0:
                inner_guess = int(input('guess the number between 10 to 20🤔 : '))
                innernum = random.randint(10,20)
                if inner_guess == innernum:
                    if time == 0:
                        print('congratues you guess in at first😂🎉🎉🎉🎉🎉🎉')
                    if time == 1:
                        print('congratues you guess in at second😂🎉🎉🎉🎉')
                    if time == 2:
                        print('congratues you guess in at third😂🎉🎉')

                    print('you guessed right👍🎉')
                    break
                else:
                    time += 1
                    attempt -= 1
                    print('you guessed wrong❌😬\n') 
        else:
            print('you guessed wrong❌😬\n')
            time += 1
            attempt -= 1

numberGuess()