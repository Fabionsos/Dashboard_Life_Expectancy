
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import ttest_ind

# Configuración de la página
st.set_page_config(
    page_title="Esperanza de vida en el mundo",
    page_icon="🌍",
    layout="wide"
)

# Cargar el dataset
df = pd.read_csv("Life Expectancy Data.csv")

# Título del dashboard
st.title("Esperanza de vida en el mundo: una mirada a la salud y el desarrollo")

st.write(
    "Explora cómo ha cambiado la esperanza de vida y cómo se relaciona "
    "con algunos indicadores de salud, educación y desarrollo de los países "
    "entre 2000 y 2015."
)

st.caption(
    f"El conjunto de datos contiene {df.shape[0]:,} registros "
    f"y {df.shape[1]} variables, correspondientes a 193 países "
    "entre los años 2000 y 2015."
)

st.divider()

# Filtros en la barra lateral
st.sidebar.header("Filtros")

# Filtro por nivel de desarrollo
categoria = st.sidebar.selectbox(
    "Selecciona el nivel de desarrollo:",
    ["Todos"] + sorted(df["Status"].dropna().unique())
)

# Filtro por esperanza de vida
vida_min = float(df["Life expectancy "].min())
vida_max = float(df["Life expectancy "].max())

rango_vida = st.sidebar.slider(
    "Selecciona el rango de esperanza de vida:",
    min_value=vida_min,
    max_value=vida_max,
    value=(vida_min, vida_max),
    step=0.1
)

# Aplicar los filtros
df_filtrado = df.copy()

if categoria != "Todos":
    df_filtrado = df_filtrado[df_filtrado["Status"] == categoria]

df_filtrado = df_filtrado[
    (df_filtrado["Life expectancy "] >= rango_vida[0]) &
    (df_filtrado["Life expectancy "] <= rango_vida[1])
]

# Sección de exploración de datos
st.header("Exploración de datos")

# Métricas principales
col1, col2, col3 = st.columns(3)

col1.metric(
    "Registros",
    f"{len(df_filtrado):,}"
)

col2.metric(
    "Esperanza de vida promedio",
    f"{df_filtrado['Life expectancy '].mean():.2f} años"
)

col3.metric(
    "Desviación estándar",
    f"{df_filtrado['Life expectancy '].std():.2f} años"
)

# Tabla con los datos filtrados
st.subheader("Datos según los filtros seleccionados")

st.dataframe(
    df_filtrado,
    use_container_width=True
)

# Sección de visualizaciones
st.header("Visualizaciones")

# Gráfico 1: Distribución de la esperanza de vida
st.subheader("¿Cómo se distribuye la esperanza de vida?")

fig1, ax1 = plt.subplots(figsize=(8, 4))

sns.histplot(
    data=df_filtrado,
    x="Life expectancy ",
    bins=25,
    kde=True,
    ax=ax1
)

ax1.set_xlabel("Esperanza de vida (años)")
ax1.set_ylabel("Cantidad de registros")
ax1.set_title("Distribución de la esperanza de vida")

st.pyplot(fig1)
plt.close(fig1)

# Gráfico 2: Escolaridad y esperanza de vida
st.subheader("¿Cómo se relaciona la escolaridad con la esperanza de vida?")

fig2, ax2 = plt.subplots(figsize=(8, 4))

sns.scatterplot(
    data=df_filtrado,
    x="Schooling",
    y="Life expectancy ",
    hue="Status",
    ax=ax2
)

ax2.set_xlabel("Escolaridad (años)")
ax2.set_ylabel("Esperanza de vida (años)")
ax2.set_title("Escolaridad y esperanza de vida")

st.pyplot(fig2)
plt.close(fig2)

# Gráfico 3: Evolución de la esperanza de vida
st.subheader("¿Cómo ha cambiado la esperanza de vida entre 2000 y 2015?")

promedio_anual = (
    df_filtrado.groupby(["Year", "Status"])["Life expectancy "]
    .mean()
    .reset_index()
)

fig3, ax3 = plt.subplots(figsize=(8, 4))

sns.lineplot(
    data=promedio_anual,
    x="Year",
    y="Life expectancy ",
    hue="Status",
    marker="o",
    ax=ax3
)

ax3.set_xlabel("Año")
ax3.set_ylabel("Esperanza de vida promedio (años)")
ax3.set_title("Evolución de la esperanza de vida")
ax3.legend(title="Nivel de desarrollo")

st.pyplot(fig3)
plt.close(fig3)

# Sección de validación estadística
st.header("Validación estadística")

st.subheader("¿Existe una diferencia en la esperanza de vida según el nivel de desarrollo?")

st.write(
    "En el análisis exploratorio se aplicó una prueba t de Welch "
    "para comparar la esperanza de vida promedio entre países "
    "desarrollados y en desarrollo."
)

# Separar los grupos usando el dataset completo
desarrollados = df[df["Status"] == "Developed"]["Life expectancy "].dropna()
en_desarrollo = df[df["Status"] == "Developing"]["Life expectancy "].dropna()

# Aplicar la prueba t de Welch
t_stat, p_value = ttest_ind(
    desarrollados,
    en_desarrollo,
    equal_var=False
)

# Mostrar resultados
col1, col2, col3 = st.columns(3)

col1.metric(
    "Promedio desarrollados",
    f"{desarrollados.mean():.2f} años"
)

col2.metric(
    "Promedio en desarrollo",
    f"{en_desarrollo.mean():.2f} años"
)

col3.metric(
    "Valor p",
    "< 0.001" if p_value < 0.001 else f"{p_value:.4f}"
)


st.subheader("¿Qué nos dicen los resultados?")

st.write(
    "En promedio, los países desarrollados tienen una esperanza "
    "de vida de aproximadamente 79 años, mientras que en los países "
    "en desarrollo es de 67 años. Esto representa una diferencia "
    "cercana a los 12 años."
)

st.write(
    "Los resultados muestran que esta diferencia es muy marcada "
    "y difícilmente se explica por una coincidencia en los datos "
    "analizados. En otras palabras, encontramos una diferencia "
    "clara en la esperanza de vida entre ambos grupos de países."
)

st.write(
    "Sin embargo, esto no significa que el nivel de desarrollo "
    "sea la única razón. También pueden influir otros factores, "
    "como el acceso a servicios de salud, la educación, las "
    "condiciones económicas y la calidad de vida."
)

# Sección de hallazgos
st.header("Hallazgos principales")
st.subheader("¿Qué analicé?")
st.write(
    "El análisis de la esperanza de vida en 193 países, entre "
    "los años 2000 y 2015, permitió identificar algunas tendencias "
    "importantes relacionadas con la salud y el desarrollo."
)

st.subheader("¿Qué encontré?")

st.write(
    "Los países desarrollados registran una esperanza de vida "
    "promedio cercana a los 79 años, mientras que en los países "
    "en desarrollo el promedio es de aproximadamente 67 años. "
    "Esta diferencia muestra que las condiciones de desarrollo "
    "están relacionadas con distintas oportunidades de vivir más años."
)
st.write(
    "Además, la esperanza de vida promedio aumentó de "
    "66,75 años en el año 2000 a 71,62 años en 2015, "
    "lo que representa una mejora de aproximadamente "
    "4,87 años durante el periodo analizado."
)
st.subheader("¿Qué significa?")

st.write(
    "Se encontró una relación positiva entre los años de escolaridad "
    "y la esperanza de vida. En general, los registros con mayor "
    "escolaridad tienden a presentar una esperanza de vida más alta. "
    "Sin embargo, esta relación no significa que la escolaridad sea "
    "la única razón que explica estos resultados."
)

st.subheader("¿Qué se recomendaría?")

st.write(
    "Se recomienda que los responsables de las políticas públicas "
    "continúen fortaleciendo las acciones relacionadas con la salud "
    "y la educación. También sería importante prestar atención a las "
    "diferencias entre países desarrollados y en desarrollo, para "
    "identificar oportunidades de mejorar las condiciones de vida. "
    "Estos resultados pueden servir como punto de partida para "
    "explorar nuevas preguntas, aunque el análisis no permite "
    "afirmar que un solo factor cause una mayor esperanza de vida."
)

st.caption(
    "Estos hallazgos corresponden al análisis exploratorio realizado "
    "con el conjunto de datos original. Los filtros del dashboard "
    "permiten explorar los registros, pero no modifican las "
    "conclusiones generales de la Tarea 3."
)
