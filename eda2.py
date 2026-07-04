import pandas as pd
import matplotlib.pyplot as plt

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

df = pd.read_excel("data/Propiedades_Precios.xlsx", sheet_name="Hoja2")

# Se seleccionan las columnas numéricas para el análisis de clustering
datos = df.select_dtypes(include="number")

print("\nVariables utilizadas:")
print(datos.columns)

# Análisis descriptivo de las variables
print("\nAnálisis descriptivo de las variables:")
print(datos.describe())

# Escalamiento de datos
scaler = StandardScaler()

datos_escalados = scaler.fit_transform(datos)

# Modelo K-Means
kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)

df["cluster"] = kmeans.fit_predict(datos_escalados)

# Resultados
print("\nCantidad de registros por cluster")
print(df["cluster"].value_counts())
print("\nPromedio de cada cluster")
print(df.groupby("cluster")[datos.columns].mean())

# Gráfico con outliers

plt.figure(figsize=(10,6))

plt.scatter(df["superficietotal_pies2"], df["precio"], c=df["cluster"], cmap="viridis", alpha=0.6)

plt.title("Agrupamiento de propiedades usando K-Means")
plt.xlabel("Superficie total (pies²)")
plt.ylabel("Precio")
plt.colorbar(label="Cluster")

plt.show()

# Copia del DataFrame
grafico = df.copy()

# Eliminar outliers de superficie
Q1 = grafico["superficietotal_pies2"].quantile(0.25)
Q3 = grafico["superficietotal_pies2"].quantile(0.75)
IQR = Q3 - Q1

grafico = grafico[
    (grafico["superficietotal_pies2"] >= Q1 - 1.5 * IQR) &
    (grafico["superficietotal_pies2"] <= Q3 + 1.5 * IQR)
]

# Eliminar outliers de precio
Q1 = grafico["precio"].quantile(0.25)
Q3 = grafico["precio"].quantile(0.75)
IQR = Q3 - Q1

grafico = grafico[
    (grafico["precio"] >= Q1 - 1.5 * IQR) &
    (grafico["precio"] <= Q3 + 1.5 * IQR)
]

# Graficar
plt.figure(figsize=(10,6))

plt.scatter(
    grafico["superficietotal_pies2"],
    grafico["precio"],
    c=grafico["cluster"],
    cmap="viridis",
    alpha=0.6
)

plt.title("Agrupamiento de propiedades usando K-Means")
plt.xlabel("Superficie total (pies²)")
plt.ylabel("Precio")
plt.colorbar(label="Cluster")

plt.show()