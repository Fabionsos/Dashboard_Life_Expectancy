
# Dashboard de Esperanza de Vida en el Mundo

## Descripción del proyecto

Este proyecto presenta un dashboard interactivo desarrollado en Streamlit para explorar la esperanza de vida en 193 países durante el periodo 2000–2015.

La aplicación permite analizar cómo se relaciona la esperanza de vida con algunos indicadores de salud, educación y desarrollo, a partir de los resultados obtenidos en el análisis exploratorio de datos de la Tarea 3.

Se seleccionó este conjunto de datos porque reúne información de esperanza de vida e indicadores relacionados con la salud, la educación y el desarrollo de 193 países entre 2000 y 2015. Su estructura permite explorar tendencias y comparar diferentes condiciones de desarrollo, dando continuidad al análisis exploratorio realizado en la Tarea 3.

## Dashboard publicado

Puedes explorar el tablero interactivo aquí:

[Ver Dashboard de Esperanza de Vida](https://dashboardlifeexpectancy-yhjjn65awezrc3legsiapl.streamlit.app/#esperanza-de-vida-en-el-mundo-una-mirada-a-la-salud-y-el-desarrollo)

## Captura del dashboard

### Indicadores clave

![Indicadores clave del dashboard](./Captura%20dashboard%201.png)

### Visualizaciones principales

![Visualizaciones principales del dashboard](Captura%20dashboard%202.png)

## Objetivo

Comunicar los principales resultados del análisis exploratorio mediante visualizaciones interactivas y filtros que faciliten la comprensión de los datos por parte de usuarios no especializados.

## Funcionalidades

- Filtrar los datos por nivel de desarrollo.
- Explorar diferentes rangos de esperanza de vida.
- Consultar métricas descriptivas.
- Visualizar los registros filtrados en una tabla.
- Analizar la distribución de la esperanza de vida.
- Explorar la relación entre escolaridad y esperanza de vida.
- Observar la evolución de la esperanza de vida entre 2000 y 2015.
- Consultar los resultados de la prueba estadística realizada en la Tarea 3.

## Principales hallazgos

- Los países desarrollados presentan una esperanza de vida promedio cercana a los 79 años, mientras que en los países en desarrollo es de aproximadamente 67 años.
- Se identificó una relación positiva entre los años de escolaridad y la esperanza de vida.
- La esperanza de vida promedio aumentó durante el periodo analizado, pasando de aproximadamente 66,75 años en 2000 a 71,62 años en 2015.
- - La prueba t de Welch identificó una diferencia estadísticamente significativa en la esperanza de vida promedio entre los países desarrollados y en desarrollo (t = 47,87; p < 0,001). Se analizaron 512 registros del grupo desarrollado y 2.416 del grupo en desarrollo.
- Se encontró una correlación positiva entre escolaridad y esperanza de vida (r = 0,752), lo que indica que mayores niveles de escolaridad se relacionan con una mayor esperanza de vida en el conjunto analizado.

Estos resultados corresponden al análisis exploratorio realizado con el conjunto de datos original y no permiten establecer relaciones de causalidad.

## Tecnologías utilizadas

- Python
- Streamlit
- Pandas
- Matplotlib
- Seaborn
- SciPy

## Archivos del proyecto

- `app.py`: código de la aplicación Streamlit.
- `Life Expectancy Data.csv`: conjunto de datos utilizado.
- `requirements.txt`: librerías necesarias para ejecutar la aplicación.

## Ejecución local

1. Clonar o descargar este repositorio.
2. Instalar las dependencias:

   ```bash
   pip install -r requirements.txt
   ```

3. Ejecutar la aplicación:

   ```bash
   streamlit run app.py
   ```

4. Abrir en el navegador la dirección local que muestra Streamlit.

## Estudiante

Fabio Nelson Sosa Mora

Tarea 4 – Programación para el análisis de datos

Universidad Nacional Abierta y a Distancia

Fecha: 06 de diciembre de 2026
