# Explorador de vehículos usados

Proyecto del sprint 7 de ciencia de datos de TripleTen. La aplicación permite explorar anuncios de vehículos usados en Estados Unidos mediante un histograma del odómetro y un gráfico de dispersión entre el kilometraje y el precio. Incluye filtros por tipo de vehículo y una muestra de los datos.

## Ejecución local

```bash
python -m venv .venv
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Antes de instalar, activa el entorno virtual o utiliza su intérprete de Python. El análisis exploratorio está en `notebooks/EDA.ipynb`. El archivo `vehicles_us.csv` proviene del conjunto de datos facilitado por TripleTen.

## Tratamiento de los datos

Se conservan los datos originales. Cada gráfico omite solo los anuncios que carecen de las variables necesarias. No se imputan valores ni se eliminan precios cero o valores extremos. Los precios representan anuncios y no ventas confirmadas; el odómetro está expresado en millas y los precios en dólares estadounidenses.

## Publicación en Render

El archivo `render.yaml` define un servicio gratuito. También puede configurarse manualmente con `pip install -r requirements.txt` como comando de construcción y `streamlit run app.py --server.address 0.0.0.0 --server.port $PORT` como comando de inicio.

Enlace público: pendiente de desplegar y verificar. El proyecto todavía no está listo para enviarse a revisión hasta completar ese paso.
