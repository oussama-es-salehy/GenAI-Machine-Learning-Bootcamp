class AnagramChecker:
    def __init__(self, word_list_file='C:/Users/admin/Desktop/GenAI & Machine Learning Bootcamp/week2/day5/exercices/sowpods.txt'):
        with open(word_list_file, 'r') as file:
            self.words = [line.strip().upper() for line in file]

    def is_valid_word(self, word):
        return word.upper() in self.words

    def is_anagram(self, word1, word2):
        return sorted(word1.upper()) == sorted(word2.upper()) and word1.upper() != word2.upper()

    def get_anagrams(self, word):
        word = word.upper()
        return [w for w in self.words if self.is_anagram(word, w)]


def clean_input(word):
    word = word.strip()
    if not word.isalpha():
        return None
    if len(word.split()) != 1:
        return None
    return word.upper()


def main():
    checker = AnagramChecker('C:/Users/admin/Desktop/GenAI & Machine Learning Bootcamp/week2/day5/exercices/sowpods.txt')
    while True:
        print("\n--- ANAGRAM CHECKER ---")
        print("1. Enter a word")
        print("2. Exit")
        choice = input("Choose an option: ").strip()
        if choice == '2':
            print("Goodbye!")
            break
        elif choice == '1':
            user_word = input("Enter a word: ")
            word = clean_input(user_word)
            if not word:
                print("Invalid input. Only one alphabetic word allowed.")
                continue
            if not checker.is_valid_word(word):
                print(f'"{word}" is not a valid English word.')
                continue
            anagrams = checker.get_anagrams(word)
            print(f"\nYOUR WORD : \"{word}\"")
            print("This is a valid English word.")
            if anagrams:
                print(f"Anagrams for your word: {', '.join(anagrams)}")
            else:
                print("No anagrams found.")
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
