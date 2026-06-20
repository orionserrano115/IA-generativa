import requests
from PIL import Image
from io import BytesIO
from urllib.parse import quote

prompt = input("Describe la imagen: ")

# Convertir espacios y caracteres especiales
prompt_url = quote(prompt)

url = f"https://image.pollinations.ai/prompt/{prompt_url}"

response = requests.get(url)

if response.status_code == 200:
    imagen = Image.open(BytesIO(response.content))
    imagen.save("imagen_generada.jpg")
    print("Imagen guardada como imagen_generada.jpg")
else:
    print("Error:", response.status_code)