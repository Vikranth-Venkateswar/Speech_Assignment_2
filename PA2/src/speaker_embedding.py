try:
    from resemblyzer import VoiceEncoder, preprocess_wav
    import numpy as np

    wav = preprocess_wav("audio/student_voice_ref.mp3")
    encoder = VoiceEncoder()

    embedding = encoder.embed_utterance(wav)

    np.save("outputs/speaker_embedding.npy", embedding)

    print("Speaker embedding saved")

except Exception as e:
    print("Could not generate speaker embedding")
    print(e)