import whisper
import requests
import json

class WhisperProcessor:
    def __init__(self, model_size="small"):
        self.model_size = model_size
        print(f"🧠 [IA] Cargando modelo Whisper '{self.model_size}' en memoria... (esto puede tardar unos segundos)")
        self.model = whisper.load_model(model_size)
        print("✔ [IA] Modelo cargado con éxito.")
        
    def get_transcription(self, audio_path):
        print(f"📝 [IA] Escuchando y transcribiendo el archivo: {audio_path}")
        result = self.model.transcribe(audio_path)
        return result
    
    def translator_to_spanish(self,texto_ingles):
        url_ollama = "http://127.0.0.1:11434/api/generate"
        prompt_maestro = f"""
        Eres un traductor profesional de inglés a español especializado en subtítulos de video.
        Tu ÚNICA tarea es traducir el texto que recibas manteniendo el contexto.

        REGLAS ESTRICTAS:
        1. CERO CHAT: No escribas introducciones, saludos, ni confirmaciones (prohibido decir "Claro", "Aquí está", etc.).
        2. EXCLUSIVIDAD: Devuelve ÚNICAMENTE el texto traducido, nada más.
        3. NATURALIDAD: Adapta los modismos al español neutro para que tengan sentido en pantalla.
        4. FORMATO: No agregues comillas extras alrededor de tu respuesta.
        
        Texto a traducir: "{texto_ingles}"
        """

        payload = {
            "model": "llama3.2",
            "prompt": prompt_maestro,
            "stream": False
        }

        respuesta = requests.post(url_ollama, json=payload)

        if respuesta.status_code == 200:
            datos = respuesta.json()
            return datos["response"].strip()
        else:
            raise  Exception(f"Fallo en Ollama: {respuesta.status_code}")
        # Instanciamos el traductor de origen automático a español ('es')
        