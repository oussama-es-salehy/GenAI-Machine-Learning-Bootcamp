def get_words_from_file(word_text):
    import os

    print("Current working directory:", os.getcwd())
    with open(word_text) as f:
        data = f.read()
        words = data.split()
    return words


import random
def get_random_sentence(length):
    words = get_words_from_file("C:/Users/admin/Desktop/GenAI & Machine Learning Bootcamp/week2/day4/Exercises/Exercises_XP/words.txt")
    random_words = random.choices(words, k=length)
    sentence = " ".join(random_words)
    return sentence.lower()

def main():
    try:
        user_input = input("Please enter the desired sentence length (between 2 and 20): ")
        try:
            length = int(user_input)
        except ValueError:
            print("Error: Please enter a valid integer.")
            return

        if length < 2 or length > 20:
            print("Error: Sentence length must be between 2 and 20 (inclusive).")
            return
        
        sentence = get_random_sentence(length)
        print(f"Generated sentence: {sentence}")
        
    except Exception as e:
        print(f"error : {e}")

if __name__ == "__main__":
    main()