import ffmpeg
import os

class AudioExtractor:
    def __init__(self,video_path):
        self.video_path = video_path
        # Generamos el nombre del audio basado en el video
        self. audio_output = "temp_audio.wav"

    def extract(self):
        print(f"--- Extrayendo audio de: {self.video_path} ---")
        try:
            (
                ffmpeg
                .input(self.video_path)
                .output(self.audio_output, acodec='pcm_s16le', ac=1, ar='16k')
                .overwrite_output()
                .run(quiet=True)
            )
            print("✔ Audio extraído con éxito.")
            return self.audio_output
        except ffmpeg.Error as e :
            print(f"❌ Error al extraer audio: {e}")
            return None