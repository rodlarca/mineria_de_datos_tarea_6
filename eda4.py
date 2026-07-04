import pandas as pd
import matplotlib.pyplot as plt

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

df = pd.read_excel("data/Propiedades_Precios.xlsx", sheet_name="Hoja2")

datos = df.select_dtypes(include="number")

scaler = StandardScaler()
datos_escalados = scaler.fit_transform(datos)

for k in [2, 3, 4]:

    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)

    df["cluster"] = kmeans.fit_predict(datos_escalados)

    plt.figure(figsize=(10, 6))

    plt.scatter(
        df["superficietotal_pies2"],
        df["precio"],
        c=df["cluster"],
        cmap="viridis",
        alpha=0.6
    )

    plt.title(f"Visualización de grupos con K-Means - {k} clusters")
    plt.xlabel("Superficie total (pies²)")
    plt.ylabel("Precio")
    plt.colorbar(label="Cluster")

    plt.show()