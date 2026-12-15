import json
import urllib.request

usuario = {"nombre": "Lucas", "rol": "test"}

datos_bytes = json.dumps(usuario).encode("utf-8")
peticion = urllib.request.Request(
    "http://127.0.0.1:5000/users",
    data=datos_bytes,
    headers={"Content-Type": "application/json"},
    method="POST",
)

with urllib.request.urlopen(peticion) as respuesta:
    print(respuesta.read().decode("utf-8"))