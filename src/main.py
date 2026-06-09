import argparse
import logging
from pathlib import Path
import subprocess
from typing import List, Dict, Any
from extractor import AudioExtractor
from translator import WhisperProcessor 

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
class VideoTranslator:
    def __init__(self, ruta_video: str):
        self.video_input = Path(ruta_video)
        self.srt_final = Path(f"{self.video_input.name}.srt")
        self.video_final = Path(f"{self.video_input.stem}_traducido.mp4")

    @staticmethod
    def formatear_tiempo(segundos: float) -> str:
        milisegundos = int((segundos - int(segundos)) * 1000)
        horas = int(segundos // 3600)
        sobrante = segundos % 3600
        minutos = int(sobrante // 60)
        seg_finales = int(sobrante % 60)
        return f"{horas:02d}:{minutos:02d}:{seg_finales:02d},{milisegundos:03d}"

    def generar_archivo_srt(self, lista_segmentos: list, procesador_ia) -> None:
        bloques_srt = []
        contador = 1 
        for segmento in lista_segmentos:
            # 1. Calcular Tiempos
            inicio = self.formatear_tiempo(segmento["start"])
            fin = self.formatear_tiempo(segmento["end"])
            
            # 2. Extraer y Traducir
            texto_ingles = segmento["text"]
            try:
                texto_espanol = procesador_ia.translator_to_spanish(texto_ingles)
            except Exception as e:
                # 👇 INYECTA ESTA LÍNEA AQUÍ 👇
                logging.error(f"🛑 ERROR REAL DE PYTHON: {repr(e)}")
                
                logging.warning(f"⚠️ Alerta: Falló la red en el segmento {contador}. Saltando...")
                texto_espanol = "[Error de traducción en este segmento]"
            
            # 3. Armar el Bloque SRT (Usamos \n para los saltos de línea de forma más limpia)
            bloque = f"{contador}\n{inicio} --> {fin}\n{texto_espanol}\n\n"
            # 4. Guardar en RAM
            bloques_srt.append(bloque)
            contador += 1
            
        with open(self.srt_final, "w", encoding="utf-8") as archivo:
            archivo.write("".join(bloques_srt))

    def ejecutar_pipeline(self) -> None:
        # 1. Verificación
        if not self.video_input.exists():
            logging.error(f"❌ Error: No encontré el video en {self.video_input}")
            return  

        # 2. Extracción
        logging.info("✅ ¡Video encontrado! Iniciando extracción...")
        extractor = AudioExtractor(self.video_input)
        audio_file = extractor.extract()

        # 3. IA y Renderizado
        if audio_file:
            logging.info(f"🎉 El archivo de audio listo es: {audio_file}")
            procesador_ia = WhisperProcessor()
            resultado_texto = procesador_ia.get_transcription(audio_file)
            
            # Delegamos la creación de subtítulos
            lista_segmentos = resultado_texto["segments"]
            self.generar_archivo_srt(lista_segmentos, procesador_ia)

            # 4. Renderizado Final
            logging.info("🎬 [DEBUG] ¡Iniciando el quemado de subtítulos en el video!")
            comando_ffmpeg = f"ffmpeg -y -i {self.video_input} -vf subtitles={self.srt_final} -c:v libx264 -c:a aac {self.video_final}"
            logging.info(f"⚙️ Ejecutando: {comando_ffmpeg}")
            subprocess.run(comando_ffmpeg, shell=True)
            logging.info("✅ ¡PROYECTO TERMINADO! Video renderizado con éxito.")

def main():
    logging.info("🚀 Iniciando AI Video Translator v2.0...")
    parser = argparse.ArgumentParser(description="Traductor automatico de Videos con IA")
    parser.add_argument("-i", "--input", required=True, help="...")
    args = parser.parse_args()
    ruta = args.input
    
    # 1. Instanciamos el objeto (Creamos la máquina)
    traductor = VideoTranslator(ruta)
    
    # 2. Presionamos el botón de inicio
    traductor.ejecutar_pipeline()

if __name__ == "__main__":
    main()