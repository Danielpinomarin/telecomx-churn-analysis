import pandas as pd
import requests

# URL del archivo JSON en GitHub
url = "https://raw.githubusercontent.com/ingridcristh/challenge2-data-science-LATAM/main/TelecomX_Data.json"

print("📡 Solicitando datos desde:", url)

try:
    # Solicitar los datos desde la URL
    response = requests.get(url)
    response.raise_for_status()  # Lanza un error si hay problemas con la solicitud

    print("✅ Respuesta recibida. Procesando JSON...")

    # Convertir JSON a DataFrame
    data = response.json()
    print("🔍 Vista previa del JSON:")
    print(data[:2])  # Muestra los primeros 2 elementos

    df = pd.DataFrame(data)
    print("🟢 DataFrame creado exitosamente. Primeras filas:")
    print(df.head())

except requests.exceptions.RequestException as e:
    print("❌ Error al descargar los datos:", e)
except ValueError as e:
    print("❌ Error al convertir JSON a DataFrame:", e)


    # Guardar los datos como CSV en la carpeta "data"
df.to_csv("data/telecomx_data.csv", index=False)
print("📁 Datos guardados exitosamente en 'data/telecomx_data.csv'")
