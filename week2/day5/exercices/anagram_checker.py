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
