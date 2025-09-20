import streamlit as st

import pandas as pd
import plotly.express as px

# Configuración de la página
st.set_page_config(
    page_title="Visualizador de Datos Interactivo",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Título y descripción de la aplicación
st.title('Visualizador de Datos con Streamlit')
st.markdown('Esta aplicación te permite explorar un conjunto de datos ficticio de ventas y marketing de una manera interactiva. Usa los filtros para modificar los gráficos.')

# --- Creación del conjunto de datos de ejemplo ---
# Para que la aplicación sea autocontenida, creamos los datos directamente en el código.
datos = {
    'Producto': ['A', 'B', 'C', 'D', 'E', 'A', 'B', 'C', 'D', 'E'],
    'Región': ['Norte', 'Norte', 'Sur', 'Sur', 'Este', 'Oeste', 'Este', 'Oeste', 'Norte', 'Sur'],
    'Ventas': [150, 200, 180, 250, 300, 190, 220, 260, 280, 310],
    'Marketing': [50, 70, 60, 80, 90, 65, 75, 85, 95, 100],
    'Mes': ['Ene', 'Ene', 'Ene', 'Feb', 'Feb', 'Feb', 'Mar', 'Mar', 'Mar', 'Abr']
}
df = pd.DataFrame(datos)

# --- Controles de la barra lateral ---
with st.sidebar:
    st.header("Opciones de Visualización")
    
    # Filtro por región
    opciones_region = st.multiselect(
        'Selecciona una o más regiones:',
        options=df['Región'].unique(),
        default=df['Región'].unique()
    )
    
    # Filtro por producto
    opciones_producto = st.multiselect(
        'Selecciona uno o más productos:',
        options=df['Producto'].unique(),
        default=df['Producto'].unique()
    )

# Filtrado de los datos basado en las selecciones del usuario
df_filtrado = df[df['Región'].isin(opciones_region) & df['Producto'].isin(opciones_producto)]

# --- Secciones de la aplicación principal ---
st.header("Datos filtrados")
st.dataframe(df_filtrado)

# Visualización 1: Gráfico de Barras de Ventas por Producto
st.header("Ventas por Producto y Región")
fig_ventas = px.bar(
    df_filtrado, 
    x='Producto', 
    y='Ventas', 
    color='Región',
    title="Ventas totales por producto, segmentadas por región",
    labels={'Ventas': 'Ventas Totales'},
    barmode='group'
)
st.plotly_chart(fig_ventas, use_container_width=True)

# Visualización 2: Gráfico de Dispersión
st.header("Relación entre Ventas y Gastos de Marketing")
fig_dispersion = px.scatter(
    df_filtrado, 
    x='Ventas', 
    y='Marketing', 
    size='Ventas',
    color='Producto',
    hover_data=['Región'],
    title='Ventas vs. Gastos de Marketing por producto',
    labels={'Ventas': 'Ventas Totales', 'Marketing': 'Gastos de Marketing'}
)
st.plotly_chart(fig_dispersion, use_container_width=True)

# Visualización 3: Gráfico de Líneas de Tendencia
st.header("Tendencia de Ventas y Marketing por Mes")
# Agrupamos los datos para la visualización de tendencia
df_agrupado = df_filtrado.groupby('Mes').agg({'Ventas': 'sum', 'Marketing': 'sum'}).reset_index()
fig_lineas = px.line(
    df_agrupado,
    x='Mes',
    y=['Ventas', 'Marketing'],
    title="Tendencia de Ventas y Marketing a lo largo del tiempo",
    labels={'value': 'Cantidad', 'variable': 'Métrica'},
    markers=True
)
st.plotly_chart(fig_lineas, use_container_width=True)

st.markdown("---")
st.markdown("Creado con ❤️ usando Streamlit y Plotly.")