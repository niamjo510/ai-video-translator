import whisper
from deep_translator import GoogleTranslator

class WhisperProcessor:
    def __init__(self, model_size="base"):
        self.model_size = model_size
        print(f"🧠 [IA] Cargando modelo Whisper '{self.model_size}' en memoria... (esto puede tardar unos segundos)")
        self.model = whisper.load_model(model_size)
        print("✔ [IA] Modelo cargado con éxito.")
        
    def get_transcription(self, audio_path):
        print(f"📝 [IA] Escuchando y transcribiendo el archivo: {audio_path}")
        result = self.model.transcribe(audio_path)
        return result
    def translator_to_spanish(self,text):
        
        # Instanciamos el traductor de origen automático a español ('es')
        traductor = GoogleTranslator(source='auto', target='es')
        resultado = traductor.translate(text)
        return resultado