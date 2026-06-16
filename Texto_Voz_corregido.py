'''1. Texto a Voz 
La idea de este proyecto es convertir un artículo existente en un archivo de audio reproducible en formato mp3. 
Para ello puedes hacer uso de bibliotecas existenes como nltk (kit de herramientas de lenguaje natural), 
newspaper3k y gtts (puedes seguir las instrucciones de instalación de pip). 
Puedes crear un programa al que proporcionarle una URL de un artículo a convertir para luego 
manejar la conversión de texto a voz.
Deberás crear un programa que permita al usuario ingresar la URL de un artículo, 
luego el programa deberá extraer el texto del artículo utilizando la biblioteca newspaper3k, 
convertir ese texto a voz utilizando gtts y finalmente guardar el archivo de audio en formato mp3.'''
import os
import sys
import subprocess

# Instala paquetes faltantes automáticamente
def install_package(package_name):
    try:
        subprocess.run(
            [sys.executable, "-m", "pip", "install", package_name],
            check=True,
            capture_output=True,
            text=True,
        )
    except subprocess.CalledProcessError as e:
        stderr = e.stderr or ""
        if "externally-managed-environment" in stderr or "externally managed environment" in stderr:
            print("No se puede instalar paquetes automáticamente porque este entorno Python está administrado externamente (PEP 668).")
            print("Crea y activa un entorno virtual dentro del proyecto y luego ejecuta el script allí:")
            print("  python -m venv .venv")
            print("  .\\.venv\\Scripts\\activate")
            print("  python Texto_Voz.py")
        else:
            print(f"Error al instalar el paquete {package_name}.\nMensaje:\n{stderr}")
        sys.exit(1)

required_packages = [
    ("newspaper3k", "newspaper"),
    ("gtts", "gtts"),
]
for package_name, import_name in required_packages:
    try:
        __import__(import_name)
    except ImportError:
        print(f"No se encontró '{import_name}'. Intentando instalar '{package_name}'...")
        install_package(package_name)

from newspaper import Article
from gtts import gTTS

# Solicitar al usuario la URL del artículo
url = input("Ingrese la URL del artículo que desea convertir a voz: ")
# Extraer el texto del artículo utilizando newspaper3k
article = Article(url)
article.download()
article.parse()
text = article.text
# Convertir el texto a voz utilizando gtts
tts = gTTS(text, lang='es')
# Guardar el archivo de audio en formato mp3
audio_file = "articulo.mp3"
tts.save(audio_file)
print(f"El artículo ha sido convertido a voz y guardado como {audio_file}.")
# Reproducir el archivo de audio de forma portátil
if sys.platform.startswith("win"):
    os.startfile(audio_file)
elif sys.platform == "darwin":
    subprocess.run(["open", audio_file], check=True)
else:
    subprocess.run(["xdg-open", audio_file], check=True)




