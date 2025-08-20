import pandas as pd
import folium

def crear_mapa_interactivo():
    """
    Crea un mapa interactivo con marcadores de colores basados en el índice de viabilidad.
    """
    try:
        # Cargar el archivo CSV analizado
        df = pd.read_csv('datos_analizados.csv')
        print("✅ Archivo 'datos_analizados.csv' cargado correctamente.")

        # Calcular el valor promedio para centrar el mapa
        lat_avg = df['latitud'].mean()
        lon_avg = df['longitud'].mean()

        # Crear el mapa base. Puedes ajustar el zoom_start para que se vea mejor.
        m = folium.Map(location=[lat_avg, lon_avg], zoom_start=4)

        # Función para determinar el color del marcador basado en el índice de viabilidad
        def obtener_color(indice):
            if indice > df['indice_viabilidad'].quantile(0.75):
                return 'green'  # Top 25% más viables
            elif indice > df['indice_viabilidad'].quantile(0.5):
                return 'lightgreen'
            elif indice > df['indice_viabilidad'].quantile(0.25):
                return 'orange'
            else:
                return 'red'   # Bottom 25% menos viables

        # Iterar sobre cada fila del DataFrame y agregar un marcador al mapa
        for _, row in df.iterrows():
            # Crear el mensaje emergente (pop-up) con información detallada
            popup_html = f"""
            <b>Ciudad:</b> {row['ciudad']}<br>
            <b>Índice de Viabilidad:</b> {row['indice_viabilidad']:.2f}<br>
            <b>Ingreso Promedio:</b> ${row['ingreso_promedio_hogar']:.2f}<br>
            <b>Densidad de Población:</b> {row['densidad_poblacion']:.0f}<br>
            <b>Costo de Alquiler:</b> ${row['costo_alquiler_promedio']:.2f}
            """
            
            folium.Marker(
                location=[row['latitud'], row['longitud']],
                popup=folium.Popup(popup_html, max_width=300),
                icon=folium.Icon(color=obtener_color(row['indice_viabilidad']), icon='info-sign')
            ).add_to(m)

        # Guardar el mapa como un archivo HTML
        m.save('mapa_viabilidad.html')
        print("✅ Mapa interactivo creado exitosamente. Se guardó como 'mapa_viabilidad.html'.")
        print("¡Ábrelo en tu navegador web para verlo!")

    except FileNotFoundError:
        print("❌ Error: No se encontró el archivo 'datos_analizados.csv'. Asegúrate de haber completado el Paso 2 correctamente.")

if __name__ == '__main__':
    crear_mapa_interactivo()