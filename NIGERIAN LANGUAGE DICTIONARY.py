
# ==========================================
# FIVE NIGERIAN LANGUAGES TRANSLATOR
# ==========================================
import tkinter as tk
from tkinter import ttk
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


LANGUAGES = ["Igbo", "Hausa", "Yoruba", "Gbagyi","Edo"]

if language not in LANGUAGES:
        result_var.set("Please select a 
language")
        return
    if word == "":
        result_var.set("Please enter a 
word")
        return
    if word in english_words:
        result_var.set(english_words[word]
[language])
    else:
        result_var.set("Word not found")

root = tk.Tk()
root.title("NAIJA TRANSLATIONS")
root.geometry("450x400")
root.resizable(False, False)

title_label = tk.Label(root, text="NAIJA 
TRANSLATIONS",
font=("Arial", 18, 
"bold"), fg="darkgreen")
title_label.pack(pady=20)

language_var = tk.StringVar(value="Select 
language")
language_menu = ttk.Combobox(root, 
textvariable=language_var,
values=LANGUAGES, state="readonly",
                             font=("Arial", 
12), width=22)
language_menu.pack(pady=10)

word_label = tk.Label(root, text="Enter 
word:", font=("Arial", 11))
word_label.pack(pady=(10, 0))
word_entry = tk.Entry(root, font=("Arial", 
12), width=25, justify="center")
word_entry.pack(pady=5)

result_var = tk.StringVar(value="")
result_label = tk.Label(root, 
textvariable=result_var,
                        font=("Arial", 14, 
"bold"), fg="blue")
result_label.pack(pady=15)

translate_button = tk.Button(root, 
text="Translate", font=("Arial", 12, 
"bold"),width=15, 
bg="green", fg="white",
command=translate)
translate_button.pack(pady=10)

root.bind("<Return>", lambda event: 
translate())

root.mainloop()
        


