import streamlit as st
import pandas as pd
import folium
from streamlit_folium import folium_static

# --- 1. Configuración de la Página ---
st.set_page_config(layout="wide", page_title="Análisis de Viabilidad Geográfica")

# --- 2. Título y Resumen del Proyecto ---
st.title("📊 Análisis de Viabilidad Geográfica para la Expansión de Negocios")
st.markdown("---")

st.header("Resumen Ejecutivo")
st.write(
    """
    Este proyecto se enfoca en el **análisis de la viabilidad de expansión de un negocio** en diferentes ubicaciones. 
    A través de un análisis de datos exploratorio y la creación de un modelo simple, hemos desarrollado un **Índice de Viabilidad** que 
    permite a los tomadores de decisiones identificar las ciudades con el mayor potencial de rentabilidad. El objetivo es proporcionar una 
    herramienta interactiva y visual que sirva de apoyo estratégico.
    """
)
st.info("💡 **Objetivo:** Identificar las ubicaciones geográficas más atractivas para una nueva inversión, basándose en variables demográficas y económicas clave.")

# --- 3. Metodología de Análisis de Datos ---
st.markdown("---")
st.header("Metodología")
st.write(
    """
    El análisis se realizó en varias etapas, cada una crucial para llegar a la conclusión final:
    
    1.  ** Uso de Datos:** utilizando un conjunto de datos con información relevante para 50 ciudades. 
        Las variables incluyen el ingreso promedio del hogar, la densidad de población, los costos de alquiler y el nivel de competencia.
    
    2.  **Cálculo del Índice de Viabilidad:** Desarrollamos una fórmula ponderada para calcular un único índice que resume la rentabilidad potencial de cada ubicación.
        La fórmula es: 
        `Índice = (Ingreso * Población) / (Costo_Alquiler * Competencia)`
        Al usar logaritmos y ponderaciones, nos aseguramos de que los valores extremos no sesguen el resultado.

    3.  **Visualización Interactiva:** Utilizamos **Folium** para crear un mapa interactivo que permite explorar las ubicaciones, y **Streamlit** para construir este dashboard completo que integra filtros y gráficos.
    """
)

# --- 4. Cargar y Preparar los Datos ---
try:
    df = pd.read_csv('datos_analizados.csv')
except FileNotFoundError:
    st.error("❌ Error: No se encontró el archivo 'datos_analizados.csv'. Asegúrate de haber completado los pasos de generación y análisis de datos.")
    st.stop()

# --- 5. Contenido Principal: Dashboard Interactivo ---
st.markdown("---")
st.header("Análisis Interactivo de Viabilidad")

# Filtros Interactivos en la barra lateral
st.sidebar.header("Filtros de Datos")
min_ingreso = st.sidebar.slider(
    'Ingreso Promedio Mínimo del Hogar ($)',
    min_value=float(df['ingreso_promedio_hogar'].min()),
    max_value=float(df['ingreso_promedio_hogar'].max()),
    value=float(df['ingreso_promedio_hogar'].min()),
)

max_costo_alquiler = st.sidebar.slider(
    'Costo de Alquiler Máximo ($)',
    min_value=float(df['costo_alquiler_promedio'].min()),
    max_value=float(df['costo_alquiler_promedio'].max()),
    value=float(df['costo_alquiler_promedio'].max()),
)

# Aplicar los filtros
df_filtrado = df[
    (df['ingreso_promedio_hogar'] >= min_ingreso) &
    (df['costo_alquiler_promedio'] <= max_costo_alquiler)
]

# Columnas para métricas clave
st.subheader("Métricas Clave del Análisis")
col1, col2, col3 = st.columns(3)
col1.metric("Ubicaciones Analizadas", len(df))
col2.metric("Ubicaciones Filtradas", len(df_filtrado))
col3.metric("Viabilidad Promedio", f"{df_filtrado['indice_viabilidad'].mean():.2f}")

# Contenedor para el mapa y los gráficos
st.markdown("---")
st.subheader("Mapa de Viabilidad por Ubicación")
col_mapa, col_graficos = st.columns([2, 1])

with col_mapa:
    if not df_filtrado.empty:
        # Función para determinar el color del marcador
        def obtener_color(indice):
            if indice > df['indice_viabilidad'].quantile(0.75):
                return 'green'
            elif indice > df['indice_viabilidad'].quantile(0.5):
                return 'lightgreen'
            elif indice > df['indice_viabilidad'].quantile(0.25):
                return 'orange'
            else:
                return 'red'
        
        # Creación del mapa Folium
        mapa = folium.Map(location=[df_filtrado['latitud'].mean(), df_filtrado['longitud'].mean()], zoom_start=4)
        
        for _, row in df_filtrado.iterrows():
            popup_html = f"""
            <b>Ciudad:</b> {row['ciudad']}<br>
            <b>Índice de Viabilidad:</b> {row['indice_viabilidad']:.2f}<br>
            <b>Ingreso Promedio:</b> ${row['ingreso_promedio_hogar']:.2f}<br>
            <b>Costo de Alquiler:</b> ${row['costo_alquiler_promedio']:.2f}<br>
            """
            
            folium.Marker(
                location=[row['latitud'], row['longitud']],
                popup=folium.Popup(popup_html, max_width=300),
                icon=folium.Icon(color=obtener_color(row['indice_viabilidad']), icon='info-sign')
            ).add_to(mapa)
        
        folium_static(mapa, width=1000)
    else:
        st.warning("No hay ubicaciones que cumplan con los criterios de los filtros.")

with col_graficos:
    st.write("📈 **Top 5 Ubicaciones Más Viables**")
    if not df_filtrado.empty:
        top_5 = df_filtrado.nlargest(5, 'indice_viabilidad')
        st.bar_chart(top_5[['ciudad', 'indice_viabilidad']].set_index('ciudad'))
        
        st.write("📉 **Top 5 Ubicaciones Menos Viables**")
        bottom_5 = df_filtrado.nsmallest(5, 'indice_viabilidad')
        st.bar_chart(bottom_5[['ciudad', 'indice_viabilidad']].set_index('ciudad'))
    else:
        st.warning("No hay datos para mostrar los gráficos.")

# --- 6. Conclusiones y Futuras Mejoras ---
st.markdown("---")
st.header("Conclusiones")
st.write(
    """
    Este análisis inicial demuestra el potencial de utilizar datos para tomar decisiones estratégicas de expansión. El Índice de Viabilidad 
    se presenta como una métrica robusta para evaluar el mercado.
    """
)
st.markdown("---")
st.markdown("Desarrollado por Luis villalobos")
