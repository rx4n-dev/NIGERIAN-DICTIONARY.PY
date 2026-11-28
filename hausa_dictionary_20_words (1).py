# Hausa to English Dictionary
# Enter one Hausa word at a time to see its English meaning.

hausa_dictionary = {
    "sannu": "Hello",
    "na gode": "Thank you",
    "ruwa": "Water",
    "abinci": "Food",
    "littafi": "Book",
    "gida": "House",
    "mutum": "Person",
    "yaro": "Boy",
    "yarinya": "Girl",
    "mace": "Woman",
    "namiji": "Man",
    "rana": "Sun",
    "wata": "Moon",
    "itace": "Tree",
    "kare": "Dog",
    "kifi": "Fish",
    "hanya": "Road",
    "makaranta": "School",
    "soyayya": "Love",
    "lafiya": "Health"
}

print("HAUSA TO ENGLISH DICTIONARY")
print("Enter 'quit' to stop.\n")

while True:
    word = input("Enter a Hausa word: ").strip().lower()

    if word == "quit":
        print("Thank you for using the dictionary!")
        break

    if word in hausa_dictionary:
        print("Meaning:", hausa_dictionary[word])
    else:
        print("Error: Word not found. Please try another word.")

    print()
