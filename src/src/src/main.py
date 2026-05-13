print("🚀 [DEBUG] ¡Python está leyendo el archivo main.py!")

from extractor import AudioExtractor
from translator import WhisperProcessor  # Importamos el cerebro de IA
import os 

def main():
    print("🔍 [DEBUG] Entrando a la función main...")
    video_input = "input/video.mp4"

    if not os.path.exists(video_input):
        print(f"❌ Error: No encontré el video en {video_input}")
        return
        
    print("✅ [DEBUG] ¡Video encontrado! Iniciando extracción...")
    
    # 1. Extraer Audio
    extractor = AudioExtractor(video_input)
    audio_file = extractor.extract()
    
    # 2. Procesar con IA (Solo si el paso 1 funcionó)
    if audio_file:
        print(f"🎉 El archivo de audio listo es: {audio_file}")
        
        # Instanciamos al traductor
        procesador_ia = WhisperProcessor()
        
        # Le pasamos el audio que extrajo ffmpeg
        resultado_texto = procesador_ia.get_transcription(audio_file)
        
        # Whisper devuelve un diccionario. El texto final está en la clave 'text'
        print("--------------------------------------------------")
        print("🗣 TEXTO EXTRAÍDO:")
        print(resultado_texto["text"])
        print("--------------------------------------------------")

if __name__ == "__main__":
    main()