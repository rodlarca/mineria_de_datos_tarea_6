import pandas as pd

# Cargar archivo Excel
df = pd.read_excel("data/Propiedades_Precios.xlsx", sheet_name="Hoja2")

# Información general
print("########################## Información general")
print("Cantidad de registros:", len(df))
print("Cantidad de columnas:", len(df.columns))

print("\nInformación del dataset")
print(df.info())

# Estadísticas descriptivas
print("########################## Estadísticas descriptivas")
print("\nEstadísticas descriptivas")
print(df.describe())

# Valores nulos
print("########################## Valores nulos")
print("\nValores nulos por columna")
print(df.isnull().sum())

# Registros duplicados
print("########################## Registros duplicados")
print("\nRegistros duplicados:", df.duplicated().sum())

# Búsqueda de valores atípicos, método IQR
print("########################## Búsqueda de valores atípicos, método IQR")
print("\nCantidad de valores atípicos por variable")

columnas_numericas = df.select_dtypes(include="number").columns

for columna in columnas_numericas:

    Q1 = df[columna].quantile(0.25)
    Q3 = df[columna].quantile(0.75)
    IQR = Q3 - Q1

    limite_inferior = Q1 - 1.5 * IQR
    limite_superior = Q3 + 1.5 * IQR

    outliers = df[
        (df[columna] < limite_inferior) |
        (df[columna] > limite_superior)
    ]

    print(f"{columna}: {len(outliers)}")