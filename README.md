# ⚡ AI VIDEO TRANSLATOR // [v1.0.0]
> **Orquestador automático de Inteligencia Artificial para extracción, traducción y renderizado de subtítulos (Hardsubbing) en terminal.**

---

## ⬛ [ DETALLES DEL SISTEMA ]

Este proyecto es una herramienta de Interfaz de Línea de Comandos (CLI) construida en Python y Dockerizada. Toma cualquier archivo de video crudo, utiliza Inteligencia Artificial para escuchar y transcribir el audio, traduce el texto, sincroniza los tiempos exactos y finalmente "quema" los subtítulos en un nuevo archivo de video listo para reproducirse.

### ⚙️ Arquitectura del Pipeline:
1. **Audio Extractor:** Separa la pista de audio (`.wav`) del video original usando `ffmpeg`.
2. **Whisper AI Engine:** Procesa el audio con el modelo `base` de OpenAI Whisper para generar transcripciones y marcas de tiempo exactas.
3. **Deep Translator:** Procesa el texto fragmento por fragmento (para evitar límites de API) traduciéndolo del inglés al español.
4. **SRT Generator:** Convierte los datos crudos a un archivo de subtítulos universal (`.srt`) con matemática de tiempos milimétrica.
5. **Video Renderer:** Inyecta (Hardsub) los subtítulos de vuelta al video usando codificación `libx264` para compatibilidad universal.

---

## ⬛ [ REQUISITOS PREVIOS ]

Para mantener el sistema limpio y aislado, toda la infraestructura corre dentro de contenedores. Solo necesitas:
* **Docker** instalado y corriendo en tu sistema.
* Un archivo de video real (formato `.mp4`).

---

## ⬛ [ INSTRUCCIONES DE USO ]

### 1. Preparación del entorno
Clona este repositorio y asegúrate de tener la estructura de carpetas correcta:
```bash
git clone [https://github.com/TuUsuario/ai-video-translator.git](https://github.com/TuUsuario/ai-video-translator.git)
cd ai-video-translator
mkdir input


2. Carga la materia prima
Coloca el video que deseas traducir dentro de la carpeta input/ y renómbralo a video.mp4.

3. Construye el contenedor (Solo la primera vez)
Terminal
docker build -t mi-traductor .

4. Ejecuta el Motor
Lanza el siguiente comando en tu terminal para iniciar la secuencia de traducción:

Terminal
docker run --rm -it -v "$PWD":/app mi-traductor python -u 
src/main.py

5. Resultado
Al finalizar el proceso, el sistema generará automáticamente un archivo llamado video_traducido.mp4 en la raíz de tu proyecto, con los subtítulos sincronizados e incrustados.