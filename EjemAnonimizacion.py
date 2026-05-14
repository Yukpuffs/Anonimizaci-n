import pandas as pd

df = pd.read_csv("usuarios.csv") # Load data

print("=== DATOS ORIGINALES ===")
print(df)

df["Nombre"] = [
    f"Usuario_{i+1:03d}"
    for i in range(len(df))
]


df["Cedula"] = df["Cedula"].astype(str)

df["Cedula"] = df["Cedula"].apply(
    lambda x: "*****" + x[-4:]
)

df["Telefono"] = df["Telefono"].astype(str)

df["Telefono"] = df["Telefono"].apply(
    lambda x: x[:3] + "****" + x[-3:]
)

df["Correo"] = df["Correo"].apply(
    lambda x: "***@" + x.split("@")[1]
)

df.drop("Direccion", axis=1, inplace=True)

df["Fecha_Nacimiento"] = pd.to_datetime(
    df["Fecha_Nacimiento"]
)

df["Fecha_Nacimiento"] = (
    df["Fecha_Nacimiento"].dt.year
)

print("\n=== DATOS ANONIMIZADOS ===")
print(df)

df.to_csv(
    "usuarios_anonimizados.csv",
    index=False
)

print("\nArchivo generado:")
print("usuarios_anonimizados.csv")