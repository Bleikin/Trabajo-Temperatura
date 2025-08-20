import pandas as pd
import matplotlib.pyplot as plt

file_path = 'datos_climaticos_argentina.csv'

df = pd.read_csv(file_path)
df['Fecha'] = pd.to_datetime(df['Fecha'])
df['Temperatura Promedio'] = (df['Temperatura Mínima'] + df['Temperatura Máxima']) / 2
df['Mes'] = df['Fecha'].dt.month

promedio_provincial = df.groupby('Provincia')['Temperatura Promedio'].mean()
provincia_calurosa = promedio_provincial.idxmax()
provincia_fria = promedio_provincial.idxmin()

df_nacional = df.groupby('Fecha')['Temperatura Promedio'].mean().reset_index()

plt.style.use('seaborn-v0_8-darkgrid')

plt.figure(figsize=(12, 6))
plt.plot(df_nacional['Fecha'], df_nacional['Temperatura Promedio'], color='coral')
plt.title('Evolución de la Temperatura Promedio en Argentina (Ene-Ago 2025)')
plt.xlabel('Fecha')
plt.ylabel('Temperatura (°C)')
plt.show()

plt.figure(figsize=(10, 8)) 
promedio_provincial_ordenado = promedio_provincial.sort_values(ascending=True)
promedio_provincial_ordenado.plot(kind='barh', color='coral')
plt.title('Promedio de Temperatura por Provincia (Ene-Ago 2025)')
plt.xlabel('Temperatura Promedio (°C)')
plt.ylabel('Provincia')
plt.tight_layout()
plt.show()

nombres_meses = {
    1: 'Enero', 2: 'Febrero', 3: 'Marzo', 4: 'Abril', 
    5: 'Mayo', 6: 'Junio', 7: 'Julio', 8: 'Agosto'
}

df['Mes_Nombre'] = df['Mes'].map(nombres_meses)

promedio_mensual_nacional = df.groupby('Mes_Nombre')['Temperatura Promedio'].mean()
orden_meses = ['Enero', 'Febrero', 'Marzo', 'Abril', 'Mayo', 'Junio', 'Julio', 'Agosto']
promedio_mensual_nacional = promedio_mensual_nacional.reindex(orden_meses)


promedio_max_provincial = df.groupby('Provincia')['Temperatura Máxima'].mean().sort_values(ascending=True)
plt.figure(figsize=(10, 8))
promedio_max_provincial.plot(kind='barh', color='darkred')
plt.title('Promedio de Temperaturas Máximas por Provincia')
plt.xlabel('Temperatura Máxima Promedio (°C)')
plt.ylabel('Provincia')
plt.tight_layout()
plt.show()

promedio_min_provincial = df.groupby('Provincia')['Temperatura Mínima'].mean().sort_values(ascending=True)
plt.figure(figsize=(10, 8))
promedio_min_provincial.plot(kind='barh', color='darkblue')
plt.title('Promedio de Temperaturas Mínimas por Provincia')
plt.xlabel('Temperatura Mínima Promedio (°C)')
plt.ylabel('Provincia')
plt.tight_layout()
plt.show()
