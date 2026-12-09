import speech_recognition as sr
from pydub import AudioSegment


def convert_voice_to_text(audio_file_path):

    wav_file = "converted_audio.wav"

    audio = AudioSegment.from_ogg(audio_file_path)

    audio.export(wav_file, format="wav")

    recognizer = sr.Recognizer()

    with sr.AudioFile(wav_file) as source:

        audio_data = recognizer.record(source)

        text = recognizer.recognize_google(audio_data)

        return text