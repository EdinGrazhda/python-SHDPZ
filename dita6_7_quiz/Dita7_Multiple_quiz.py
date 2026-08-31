def check_question (guess, answer):
    global score
    guessing = True
    attempt = 0
    while guessing and attempt < 3:
        if guess.lower() == answer.lower():
            print('Correct answer')
            score = score + 3 - attempt
            guessing = False
        else:
            if attempt < 2:
                guess = input('Wrong answer. Try again. ')
            attempt = attempt + 1

    if attempt == 3:
        print('The correct answer is ' + answer)

score = 0
print('Multiple Choice Quiz!')
question1= input('How many rings are on the Olympic flag?\n A) None\n B) 4\n C) 5\n D) 7\n \
Enter: A, B, C, or D ')
check_question(question1, 'B')
question2= input('What does the Italian word pomodoro mean?\n A) Novel\n B) Tomato\n C) General\n D) Bull\n \
Enter: A, B, C, or D ')
check_question(question2, 'B')
print('Your final result is ' + str(score))


