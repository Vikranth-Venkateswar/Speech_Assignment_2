translation_dict = {
    "speech": "वाणी",
    "audio": "ध्वनि",
    "language": "भाषा",
    "signal": "संकेत",
    "noise": "शोर",
    "speaker": "वक्ता",
    "system": "प्रणाली"
}

with open("outputs/transcript.txt", "r", encoding="utf-8") as f:
    words = f.read().lower().split()

translated_words = []

for word in words:
    clean_word = word.strip(".,!?")
    translated_words.append(translation_dict.get(clean_word, clean_word))

with open("outputs/translated_maithili.txt", "w", encoding="utf-8") as f:
    f.write(" ".join(translated_words))

print("Translation saved")