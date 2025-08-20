import pandas as pd
import numpy as np
import random

def generar_datos_viabilidad(num_ubicaciones=50):
    """
    Genera un DataFrame de Pandas con datos ficticios para el análisis de viabilidad geográfica.
    """
    # Lista de ciudades ficticias para dar un toque de realismo
    ciudades = [
        "Metrópolis", "Oasisville", "Tech City", "Puertovista", "Río Verde",
        "Pueblo Esperanza", "Villa Luz", "Ciudad Futuro", "San Juan", "Brisas del Mar",
        "Valle del Sol", "Floraville", "Nueva Alianza", "Centralia", "Montaña Clara",
        "Estrella", "Norte Grande", "Sol Dorado", "Aguas Vivas", "Piedras Negras",
        "Gran Desafío", "Paso Ancho", "Playa Serena", "Viento Veloz", "Ojo de Tigre",
        "Lugar Feliz", "Camino Real", "Sierra Nevada", "Punta Arena", "Lago Azul",
        "Cabo Verde", "Selva Negra", "Pico Blanco", "Loma Encantada", "Sol Naciente",
        "Bosque Escondido", "Canyon Grande", "Valle Tranquilo", "Villa del Lago", "Ciudad Eterna",
        "Puerto del Este", "Cruce del Norte", "Faro Brillante", "Rincón Mágico", "Costa Rica",
        "Montaña Fuerte", "Río Lento", "Villa Hermosa", "La Paz", "Sol del Sur"
    ]
    
    # Generar datos aleatorios para cada ubicación
    data = {
        'ciudad': random.sample(ciudades, num_ubicaciones),
       # Coordenadas que simulan ubicaciones a lo largo de Chile
# Latitud: desde el norte (-18) hasta el sur (-55)
# Longitud: desde el este (-68) hasta el oeste (-73)
'latitud': np.random.uniform(-55, -18, num_ubicaciones),
'longitud': np.random.uniform(-73, -68, num_ubicaciones),
        'ingreso_promedio_hogar': np.random.normal(55000, 15000, num_ubicaciones).round(2),
        'densidad_poblacion': np.random.normal(3000, 1000, num_ubicaciones).round(0),
        'edad_promedio': np.random.normal(35, 5, num_ubicaciones).round(1),
        'costo_alquiler_promedio': np.random.normal(1200, 400, num_ubicaciones).round(2),
        'competencia_negocios': np.random.randint(1, 20, num_ubicaciones),
    }

    # Asegurarse de que los valores no sean negativos
    data['ingreso_promedio_hogar'] = np.maximum(data['ingreso_promedio_hogar'], 20000)
    data['densidad_poblacion'] = np.maximum(data['densidad_poblacion'], 500)
    data['costo_alquiler_promedio'] = np.maximum(data['costo_alquiler_promedio'], 500)

    df = pd.DataFrame(data)
    
    # Guardar el DataFrame en un archivo CSV
    df.to_csv('datos_viabilidad.csv', index=False)
    print("¡Base de datos ficticia creada exitosamente! Se guardó como 'datos_viabilidad.csv' en tu carpeta de proyecto.")

if __name__ == '__main__':
    generar_datos_viabilidad()