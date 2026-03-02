import pandas as pd

# Cargar los datos desde el CSV
df = pd.read_csv("data/telecomx_data.csv")

# Dimensiones
print("📏 Dimensiones del dataset:")
print(f"Filas: {df.shape[0]}, Columnas: {df.shape[1]}\n")

# Columnas y tipos
print("📋 Columnas y tipos de datos:")
print(df.dtypes)

# Info general
print("\n🧠 Información general del DataFrame:")
print(df.info())

# Primeras filas
print("\n👀 Primeras 5 filas:")
print(df.head())
