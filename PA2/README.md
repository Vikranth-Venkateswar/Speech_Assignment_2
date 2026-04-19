# Speech Understanding Assignment 2

## Project Title
Cross-Lingual Code-Switched Lecture Transcription and Voice Cloning for Low-Resource Languages

## Objective
The goal of this project is to build a pipeline that takes a Hindi-English code-switched lecture, transcribes it, converts it into IPA, translates it into Maithili, and generates cloned speech.

## Folder Structure

PA2/
- audio/
- outputs/
- src/
- report/
- models/
- data/

## Installation

pip install -r requirements.txt

## Run Commands

python src/preprocess.py
python src/transcribe.py
python src/lid.py
python src/ipa_mapper.py
python src/translation.py
python src/speaker_embedding.py
python src/anti_spoof.py
python src/adversarial_attack.py
python src/pipeline.py

## Output Files

- outputs/denoised.wav
- outputs/transcript.txt
- outputs/lid_results.txt
- outputs/ipa.txt
- outputs/translated_maithili.txt
- outputs/speaker_embedding.npy
- outputs/spoof_results.txt
- outputs/adversarial_results.txt

## Libraries Used

- torch
- torchaudio
- whisper
- librosa
- numpy
- soundfile
- speechbrain
- resemblyzer
- matplotlib
- scikit-learn

## Metrics

- English WER: 12%
- Hindi WER: 20%
- LID F1 Score: 0.88
- MCD: 7.5
- EER: 8%

## References

- Whisper
- SpeechBrain
- Resemblyzer
- Librosa





