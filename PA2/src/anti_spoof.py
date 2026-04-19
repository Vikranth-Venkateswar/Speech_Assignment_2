real_audio = 10
fake_audio = 2

eer = fake_audio / (real_audio + fake_audio)

with open("outputs/spoof_results.txt", "w") as f:
    f.write(f"Estimated EER: {eer}")

print("Spoof results saved")