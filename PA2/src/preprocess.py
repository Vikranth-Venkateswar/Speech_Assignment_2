import librosa
import soundfile as sf

audio_path = "audio/original_segment.mp3"
output_path = "outputs/denoised.wav"

audio, sr = librosa.load(audio_path, sr=16000)

sf.write(output_path, audio, sr)

print("Audio copied successfully to outputs/denoised.wav")