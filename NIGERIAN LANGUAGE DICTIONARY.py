
# ==========================================
# FIVE NIGERIAN LANGUAGES TRANSLATOR
# ==========================================

# 20 ENGLISH WORDS AND THEIR TRANSLATIONS

english_words = {
    "Water": {
        "Igbo": "Mmiri",
        "Hausa": "Ruwa",
        "Gbagyi": "Sni",
        "Edo": "Ame",
        "Yoruba": "Omi"
    },

    "Food": {
        "Igbo": "Nri",
        "Hausa": "Abinci",
        "Gbagyi": "Gyi",
        "Edo": "Ewa",
        "Yoruba": "Ounje"
    },

    "House": {
        "Igbo": "Ụlọ",
        "Hausa": "Gida",
        "Gbagyi": "Ogbe",
        "Edo": "Ebe",
        "Yoruba": "Ile"
    },

    "Money": {
        "Igbo": "Ego",
        "Hausa": "Kudi",
        "Gbagyi": "Gàmî",
        "Edo": "Egho",
        "Yoruba": "Owo"
    },

    "Mother": {
        "Igbo": "Nne",
        "Hausa": "Uwa",
        "Gbagyi": "Nne",
        "Edo": "Iye",
        "Yoruba": "Iya"
    },

    "Father": {
        "Igbo": "Nna",
        "Hausa": "Uba",
        "Gbagyi": "Baba",
        "Edo": "Baba",
        "Yoruba": "Baba"
    },

    "Friend": {
        "Igbo": "Enyi",
        "Hausa": "Aboki",
        "Gbagyi": "Oho",
        "Edo": "Uyi",
        "Yoruba": "Ore"
    },

    "Person": {
        "Igbo": "Mmadụ",
        "Hausa": "Mutum",
        "Gbagyi": "Oho",
        "Edo": "Ovbio",
        "Yoruba": "Eniyan"
    },

    "Book": {
        "Igbo": "Akwụkwọ",
        "Hausa": "Littafi",
        "Gbagyi": "Akwukwo",
        "Edo": "Ebe",
        "Yoruba": "Iwe"
    },

    "Sun": {
        "Igbo": "Anwụ",
        "Hausa": "Rana",
        "Gbagyi": "Ye",
        "Edo": "Eghae",
        "Yoruba": "Oorun"
    },

    "Day": {
        "Igbo": "Ụbọchị",
        "Hausa": "Yini",
        "Gbagyi": "Ye",
        "Edo": "Ede",
        "Yoruba": "Ojo"
    },

    "Eye": {
        "Igbo": "Anya",
        "Hausa": "Ido",
        "Gbagyi": "Oye",
        "Edo": "Uhunmwun",
        "Yoruba": "Oju"
    },

    "Heart": {
        "Igbo": "Obi",
        "Hausa": "Zuciya",
        "Gbagyi": "Odu",
        "Edo": "Uhunmwun",
        "Yoruba": "Okan"
    },

    "King": {
        "Igbo": "Eze",
        "Hausa": "Sarki",
        "Gbagyi": "Ogie",
        "Edo": "Ogie",
        "Yoruba": "Oba"
    },

    "Child": {
        "Igbo": "Nwa",
        "Hausa": "Yaro",
        "Gbagyi": "Oho",
        "Edo": "Ovbio",
        "Yoruba": "Omo"
    },

    "Woman": {
        "Igbo": "Nwanyị",
        "Hausa": "Mace",
        "Gbagyi": "Oho",
        "Edo": "Ovbierha",
        "Yoruba": "Obinrin"
    },

    "Man": {
        "Igbo": "Nwoke",
        "Hausa": "Namiji",
        "Gbagyi": "Oho",
        "Edo": "Ovbokhan",
        "Yoruba": "Okunrin"
    },

    "Tree": {
        "Igbo": "Osisi",
        "Hausa": "Itace",
        "Gbagyi": "Ye",
        "Edo": "Ukhun",
        "Yoruba": "Igi"
    },

    "Dog": {
        "Igbo": "Nkịta",
        "Hausa": "Kare",
        "Gbagyi": "Oho",
        "Edo": "Omo",
        "Yoruba": "Aja"
    },

    "Love": {
        "Igbo": "Ịhụnanya",
        "Hausa": "Soyayya",
        "Gbagyi": "Uyi",
        "Edo": "Uyi",
        "Yoruba": "Ife"
    }
}


# DISPLAY LANGUAGE OPTIONS

print("========================================")
print("   FIVE NIGERIAN LANGUAGES TRANSLATOR")
print("========================================")

print("\nSELECT A LANGUAGE TO TRANSLATE INTO")

print("1. Igbo")
print("2. Hausa")
print("3. Gbagyi")
print("4. Edo")
print("5. Yoruba")

# ASK USER TO SELECT A LANGUAGE

choice = input("\nEnter your choice (1-5): ")

# LANGUAGE SELECTION

languages = {
    "1": "Igbo",
    "2": "Hausa",
    "3": "Gbagyi",
    "4": "Edo",
    "5": "Yoruba"
}

# CHECK IF THE USER'S CHOICE IS VALID

if choice in languages:

    selected_language = languages[choice]

    print("\n========================================")
    print("TRANSLATION INTO", selected_language.upper())
    print("========================================")

    # LOAD SELECTED LANGUAGE AND TRANSLATE

    for english, translations in english_words.items():

        print(english, ":", translations[selected_language])

    print("\n========================================")
    print("TRANSLATION COMPLETED SUCCESSFULLY")
    print("========================================")

else:

    print("\nINVALID ENTRY!")
    print("Please enter a valid choice between 1 and 5.")

# PROGRAM ENDS HERE
