from googletrans import Translator
french_words= ["Bonjour", "Au revoir", "Bienvenue", "A bientôt"] 

output={}

translator = Translator()
for word in french_words:
    output[word]=translator.translate(word, dest='en').text



print(output)


