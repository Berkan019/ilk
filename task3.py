
sentence = input("cümle giriniz: ")

characters = len(sentence.replace(" ", ""))

words = sentence.split()

word_count = len(words)

unique_words = set(words)

longest_word = ""

for word in words:
    if len(word) > len(longest_word):
        longest_word = word

print("sayılan karakter:", characters)
print("Kelime sayısı:", word_count)
print("Benzersiz kelimeler:", unique_words)
print("En uzun kelime:", longest_word)
