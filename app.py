"""Panel interactivo para explorar anuncios de vehículos usados."""
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Explorador de vehículos", layout="wide")


@st.cache_data
def cargar_datos():
    """Carga los anuncios sin modificar los valores originales."""
    return pd.read_csv(Path(__file__).parent / "vehicles_us.csv")


datos = cargar_datos()
st.header("Explorador de vehículos usados")
st.write("Explora los precios y el kilometraje de los vehículos anunciados en Estados Unidos.")
tipos = sorted(datos["type"].dropna().unique())
seleccion = st.sidebar.multiselect("Tipo de vehículo", tipos)
filtrados = datos[datos["type"].isin(seleccion)] if seleccion else datos
st.caption("Sin selección se muestran todos los tipos. Los precios están en dólares estadounidenses y el odómetro en millas.")
columna1, columna2 = st.columns(2)
columna1.metric("Anuncios seleccionados", f"{len(filtrados):,}")
columna2.metric("Precio mediano (USD)", f"{filtrados['price'].median():,.0f}")

if st.button("Construir histograma"):
    st.subheader("Distribución del kilometraje")
    validos = filtrados.dropna(subset=["odometer"])
    st.caption(f"Se muestran {len(validos):,} anuncios con odómetro registrado.")
    figura = px.histogram(validos, x="odometer", nbins=50,
                          labels={"odometer": "Odómetro (millas)"})
    figura.update_layout(yaxis_title="Número de anuncios")
    st.plotly_chart(figura, width="stretch")

if st.button("Construir gráfico de dispersión"):
    st.subheader("Precio y kilometraje")
    validos = filtrados.dropna(subset=["odometer", "price"])
    st.caption(f"Se muestran {len(validos):,} anuncios con precio y odómetro registrados.")
    figura = px.scatter(validos, x="odometer", y="price", opacity=0.35,
                        labels={"odometer": "Odómetro (millas)", "price": "Precio (USD)"})
    st.plotly_chart(figura, width="stretch")

if st.checkbox("Mostrar una muestra de los datos"):
    st.dataframe(filtrados.head(100), hide_index=True)

st.caption("Los valores faltantes se excluyen únicamente del gráfico que los necesita. Los precios cero y los valores extremos se conservan; los anuncios no equivalen a ventas realizadas.")

