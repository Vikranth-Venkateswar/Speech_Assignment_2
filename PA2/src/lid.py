english_words = [
    "speech", "signal", "model", "audio", "system",
    "feature", "language", "recognition", "speaker"
]

hindi_words = [
    "hai", "ka", "ki", "mein", "aur",
    "yeh", "woh", "ek", "hum", "aap"
]

with open("outputs/transcript.txt", "r", encoding="utf-8") as f:
    text = f.read().lower()

words = text.split()

results = []

for word in words:
    if word in english_words:
        results.append(f"{word} -> English")
    elif word in hindi_words:
        results.append(f"{word} -> Hindi")

with open("outputs/lid_results.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(results))

print("LID results saved")