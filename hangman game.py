import random

words = ["Python" , "codealpha" , "internship" , "developer" ,  "programming"]

random_words = random.choice(words)

display = ["_"] * len(random_words)

attempts = 5

print("welcome to hangmane game!")
print("word: "+" ".join(display))

while attempts > 0 and "_" in display:
        guess = input("enter the letter: ").lower()
        if guess in random_words:
                for i in range(len(random_words)):
                        if random_words[i] == guess:
                                display[i] = guess
                print("Correct guess!") 
        else:
                attempts -= 1
                print("Wrong Guess! Attempts left: " , attempts)

        print("word: "+" ".join(display))
if "_" not in display:
        print("You win the game!" , random_words)
else:
        print("Youe lose the game!" , random_words)