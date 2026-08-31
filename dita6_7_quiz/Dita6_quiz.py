#Krijimi i nje quizi me Python duke perdorur funksionet:
def check_question (guess, answer): #krijimi i nje funksioni
    global score    #deklaro variablen score qe te jete global
    guessing = True #nese e qellon pergjigjen atehere prano si  true
    attempt = 1 #nese ka tentuar atehere beje = 1
    while guessing and attempt < 4: #derisa qellimet dhe tentimet jane me te vogel se 4
        if guess.upper() == answer.upper(): #jane me shkronja te vogla(por e merr edhe shkronjat e mdhaja)
            print('Correct answer')
            score = score + 1 
            guessing = False
        else:
            if attempt < 3:
                guess = input('Wrong answer. Try again. ')
            attempt = attempt + 1
    if attempt == 4:
        print('The correct answer is ' + answer)
score = 0
print('Guess the Capital Cities!')
question1 = input('What is Capital city of France? ')
check_question(question1, 'paris')
question2 = input('What is Capital city of Cuba? ')
check_question(question2, 'havana')
question3 = input('What is Capital city of Egypt? ')
check_question(question3, 'cairo')
print('Your final result is ' + str(score))


