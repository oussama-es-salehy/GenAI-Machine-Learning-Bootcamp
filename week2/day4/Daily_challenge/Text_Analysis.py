class Text:
    def __init__(self,text=""):
        self.text=text
    
    def word_frequency(self, word):
        words = self.text.lower().split()
        count = words.count(word)
        if count > 0:
            return count
        else:
            return f"Le mot '{word}' n'a pas été trouvé dans le texte."
    

    def unique_words(self):
        words = self.text.lower().split()
        unique = set(words)
        return list(unique)
    
    def most_common_word(self):
        words = self.text.lower().split()
        if not words:
           return None

        word_counts = {}
        for word in words:
          if word in word_counts:
              word_counts[word] += 1
          else:
            word_counts[word] = 1

        most_common = max(word_counts, key=word_counts.get)
        return most_common
    
    @classmethod
    def from_file(cls, file_path):
        with open(file_path, "r") as f:
            content = f.read()
        return cls(content)
    

class TextModification(Text):

    def remove_punctuation(self):
        import string
        return self.text.translate(str.maketrans("", "", string.punctuation))

    def remove_stop_words(self):
        stop_words = {
            "a", "an", "the", "is", "in", "on", "at", "for", "with", "and", "or", 
            "but", "of", "to", "from", "by", "this", "that", "these", "those", "it",
            "as", "be", "are", "was", "were", "will", "would", "can", "could", "i",
            "you", "he", "she", "they", "we", "my", "your", "his", "her", "their",
            "our", "me", "him", "them", "what", "which", "who", "whom", "whose",
            "do", "does", "did", "have", "has", "had", "not", "no", "yes"
        }
        words = self.text.lower().split()
        filtered_words = [word for word in words if word not in stop_words]
        return " ".join(filtered_words)
    
    def remove_special_characters(self):
        import re
        return re.sub(r"[^A-Za-z0-9\s]", "", self.text)
    




texte = "Hello! This is an example text, with punctuation & special_characters #2025. Hello!"
analyzer = Text(texte)

print("Word frequency 'Hello':", analyzer.word_frequency("Hello"))
print("Most common word:", analyzer.most_common_word())
print("Unique words:", analyzer.unique_words())

mod_text = TextModification(texte)
print("Sans ponctuation:", mod_text.remove_punctuation())
print("Sans stop words:", mod_text.remove_stop_words())
print("Sans caractères spéciaux:", mod_text.remove_special_characters())