import pandas as pd
import numpy as np

def analizar_datos_viabilidad():
    """
    Lee los datos, calcula el índice de viabilidad y los guarda en un nuevo archivo.
    """
    try:
        # 1. Cargar el archivo CSV
        df = pd.read_csv('datos_viabilidad.csv')
        print("✅ Archivo 'datos_viabilidad.csv' cargado correctamente.")
        print("\nPrimeras 5 filas del dataset:")
        print(df.head())
        
        # 2. Calcular el Índice de Viabilidad (la parte central del análisis)
        # La fórmula es: (Ingreso_Promedio * Densidad_Poblacion) / (Costo_Alquiler * Competencia)
        # Usamos logaritmos para normalizar los valores y evitar que una variable domine demasiado.
        
        # Evitar ceros en el denominador y log(0)
        df['ingreso_promedio_hogar'] = df['ingreso_promedio_hogar'].replace(0, 1)
        df['densidad_poblacion'] = df['densidad_poblacion'].replace(0, 1)
        df['costo_alquiler_promedio'] = df['costo_alquiler_promedio'].replace(0, 1)
        df['competencia_negocios'] = df['competencia_negocios'].replace(0, 1)

        # Usar una fórmula ponderada
        df['indice_viabilidad'] = (
            (np.log(df['ingreso_promedio_hogar']) * 0.4) + 
            (np.log(df['densidad_poblacion']) * 0.3) -
            (np.log(df['costo_alquiler_promedio']) * 0.2) -
            (np.log(df['competencia_negocios']) * 0.1)
        )
        
        print("\n✅ Columna 'indice_viabilidad' calculada exitosamente.")
        
        # 3. Ordenar las ubicaciones por su viabilidad y guardar el resultado
        df = df.sort_values(by='indice_viabilidad', ascending=False)
        
        # 4. Guardar el nuevo DataFrame con el índice en un archivo CSV
        df.to_csv('datos_analizados.csv', index=False)
        
        print("✅ Datos analizados guardados en 'datos_analizados.csv'.")
        print("\nLas 5 ubicaciones más rentables:")
        print(df[['ciudad', 'indice_viabilidad']].head())

    except FileNotFoundError:
        print("❌ Error: No se encontró el archivo 'datos_viabilidad.csv'. Asegúrate de haber completado el Paso 1 correctamente.")

if __name__ == '__main__':
    analizar_datos_viabilidad()