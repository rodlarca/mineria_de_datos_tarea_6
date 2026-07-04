import pandas as pd
import matplotlib.pyplot as plt

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score

df = pd.read_excel("data/Propiedades_Precios.xlsx", sheet_name="Hoja2")

# Seleccionar variables numéricas
datos = df.select_dtypes(include="number")

# Escalar los datos
scaler = StandardScaler()
datos_escalados = scaler.fit_transform(datos)

# Comparar K-Means con 2, 3 y 4 clusters

resultados = []

for k in [2, 3, 4]:

    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)

    clusters = kmeans.fit_predict(datos_escalados)

    inertia = kmeans.inertia_
    silhouette = silhouette_score(datos_escalados, clusters)

    resultados.append({"clusters": k, "inertia": inertia, "silhouette": silhouette})

    print(f"\n########################## K-Means con {k} clusters")
    print("Inertia:", inertia)
    print("Silhouette Score:", silhouette)

    print("\nCantidad de registros por cluster:")
    print(pd.Series(clusters).value_counts().sort_index())

# Convertir resultados a DataFrame
resultados_df = pd.DataFrame(resultados)

print("\n########################## Comparación final")
print(resultados_df)

# Gráfico comparativo

plt.figure(figsize=(8,5))

plt.plot(
    resultados_df["clusters"],
    resultados_df["silhouette"],
    marker="o"
)

plt.title("Comparación de clusters usando Silhouette Score")
plt.xlabel("Cantidad de clusters")
plt.ylabel("Silhouette Score")
plt.xticks([2, 3, 4])

plt.show()