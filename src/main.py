print("🚀 [DEBUG] ¡Python está leyendo el archivo main.py!")

from extractor import AudioExtractor
from translator import WhisperProcessor 
from deep_translator import GoogleTranslator
import os 
import subprocess

def formatear_tiempo(segundos):
    milisegundos = int((segundos-int(segundos))*1000)
    horas = segundos //3600
    sobrante = segundos % 3600
    minutos= sobrante// 60
    segundos = int(sobrante%60)
    return f"{int(horas):02d}:{int(minutos):02d}:{int(segundos):02d},{milisegundos:03d}"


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
    
    # 2. Procesar con IA
    if audio_file:
        print(f"🎉 El archivo de audio listo es: {audio_file}")
        procesador_ia = WhisperProcessor()
        
        # Obtenemos el texto de Whisper
        resultado_texto = procesador_ia.get_transcription(audio_file)
        texto_ingles = resultado_texto["text"]
        
        print("--------------------------------------------------")
        print("🗣 TEXTO EN INGLÉS:")
        print(texto_ingles)
        print (resultado_texto["segments"])
        print("--------------------------------------------------")

        # Imaginemos que ya extrajimos esto de la IA:
        lista_segmentos = resultado_texto["segments"]

            # Variable para guardar todo el texto final
        srt_final = ""
        contador = 1

        for segmento in lista_segmentos:
            print(f"⚙️ Traduciendo segmento {contador}...")
            # 1. Transformar tiempos usando TU función
            inicio_reloj = formatear_tiempo(segmento["start"])
            fin_reloj = formatear_tiempo(segmento["end"])
                
            # 2. Extraer texto y traducirlo (Imagina que tienes tu procesador_ia listo)
            texto_ingles = segmento["text"]
            texto_espanol = procesador_ia.translator_to_spanish(texto_ingles)
                
            # 3. Armar el bloque de este segmento específico (Nota la flecha y los Enters)
            bloque = f"""{contador}
{inicio_reloj} --> {fin_reloj}
{texto_espanol}
"""
                
            # 4. Sumar este bloque al texto final y subir el contador para el siguiente ciclo
            srt_final = srt_final + bloque
            contador = contador + 1

            # Al final del bucle, imprimimos para ver si funcionó
        print(srt_final)
        print("--------------------------------------------------")
    with open("video.mp4.srt", "w", encoding="utf-8") as archivo:
        archivo.write(srt_final)
        print("--------------------------------------------------")
    print("🎬 [DEBUG] ¡Iniciando el quemado de subtítulos en el video!")
    
    # Definimos dónde queremos guardar el resultado
    video_final = "video_traducido.mp4"
    archivo_subtitulos = "video.mp4.srt"
    
    # 1. Construimos el comando como si lo fuéramos a escribir en la terminal
    # Usa las variables: video_input, archivo_subtitulos, video_final
    comando_ffmpeg = f"ffmpeg -i {video_input} -vf subtitles={archivo_subtitulos} {video_final}"
    
    # 2. Le pedimos a Python que lance ese comando a la terminal
    print(f"⚙️ Ejecutando: {comando_ffmpeg}")
    
    # subprocess.run necesita saber qué comando ejecutar
    subprocess.run(comando_ffmpeg, shell=True)
    
    print("✅ ¡PROYECTO TERMINADO! Video renderizado con éxito.")

if __name__ == "__main__":
    main()