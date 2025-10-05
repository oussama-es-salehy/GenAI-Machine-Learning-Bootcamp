import random

wordslist = ['correction', 'childish', 'beach', 'python', 'assertive', 'interference', 'complete', 'share', 'credit card', 'rush', 'south']
word = random.choice(wordslist)
guessed = []
hidden = ["*" if ch != " " else " " for ch in word]
tries = 6

while tries > 0 and "*" in hidden:
    print("Word:", "".join(hidden))
    print("Guessed letters:", " ".join(guessed))
    guess = input("Guess a letter: ").lower()

    if not guess.isalpha() or len(guess) != 1:
        print("Enter a single letter.")
        continue
    if guess in guessed:
        print("You already guessed that letter.")
        continue

    guessed.append(guess)

    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                hidden[i] = guess
        print("Good guess!")
    else:
        tries -= 1
        print("Wrong guess! Tries left:", tries)

if "*" not in hidden:
    print("You win! The word was:", word)
else:
    print("You lose! The word was:", word)
