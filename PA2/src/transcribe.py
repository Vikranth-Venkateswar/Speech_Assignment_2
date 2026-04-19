import whisper

model = whisper.load_model("tiny")

result = model.transcribe("outputs/denoised.wav")

print(result["text"])

with open("outputs/transcript.txt", "w", encoding="utf-8") as f:
    f.write(result["text"])

print("Transcript saved")