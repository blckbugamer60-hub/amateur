import json
import urllib.request
from bs4 import BeautifulSoup
import requests

URL_WEB = "https://quotes.toscrape.com/"
URL_API = "http://127.0.0.1:5000/users"


def enviar_registro(datos):
    cuerpo = json.dumps(datos).encode("utf-8")
    peticion = urllib.request.Request(
        URL_API,
        data=cuerpo,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(peticion) as respuesta:
        return respuesta.read().decode("utf-8")


def main():
    respuesta = requests.get(URL_WEB, timeout=10)
    respuesta.raise_for_status()

    sopa = BeautifulSoup(respuesta.text, "html.parser")
    tarjetas = sopa.select(".quote")

    for tarjeta in tarjetas[:3]:
        autor = tarjeta.select_one(".author").get_text(strip=True)
        cita = tarjeta.select_one(".text").get_text(strip=True)

        registro = {
            "nombre": autor,
            "rol": cita,
        }
        salida = enviar_registro(registro)
        print("OK ->", salida)


if __name__ == "__main__":
    main()