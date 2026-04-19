ipa_dict = {
    "speech": "/spiːtʃ/",
    "audio": "/ɔːdioʊ/",
    "language": "/læŋgwɪdʒ/",
    "signal": "/sɪgnəl/",
    "hai": "/hɛ/",
    "ka": "/kaː/",
    "ki": "/kiː/",
    "mein": "/meɪn/"
}

with open("outputs/transcript.txt", "r", encoding="utf-8") as f:
    words = f.read().lower().split()

ipa_output = []

for word in words:
    clean_word = word.strip(".,!?")
    ipa_output.append(ipa_dict.get(clean_word, clean_word))

with open("outputs/ipa.txt", "w", encoding="utf-8") as f:
    f.write(" ".join(ipa_output))

print("IPA mapping saved")