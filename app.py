import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import ttest_ind, pearsonr

# Configuración de la página
st.set_page_config(
    page_title="Esperanza de vida en el mundo",
    page_icon="🌍",
    layout="wide"
)

# Cargar el dataset
df_original = pd.read_csv("Life Expectancy Data.csv")
vida_col = "Life expectancy "

# Preparar datos con esperanza de vida válida para los análisis
df = df_original.dropna(subset=[vida_col]).copy()

# Valores generales del conjunto de datos
n_registros_originales = len(df_original)
n_registros_validos = len(df)
n_sin_vida = n_registros_originales - n_registros_validos
n_paises_originales = df_original["Country"].nunique()
n_paises_validos = df["Country"].nunique()

# Título del dashboard
st.title("Esperanza de vida en el mundo: una mirada a la salud y el desarrollo")

st.write(
    "Explora cómo ha cambiado la esperanza de vida y cómo se relaciona "
    "con algunos indicadores de salud, educación y desarrollo de los países "
    "entre 2000 y 2015."
)

st.caption(
    f"El archivo original contiene {n_registros_originales:,} registros y "
    f"{df_original.shape[1]} variables de {n_paises_originales} países. "
    f"Para los análisis de esperanza de vida se utilizan {n_registros_validos:,} "
    f"registros válidos, correspondientes a {n_paises_validos} países con al menos "
    f"un dato válido. Se excluyen {n_sin_vida} registros sin esperanza de vida."
)

st.info(
    "Cada país aparece en varios años (hasta 16 observaciones, una por año). "
    "Por ello, los registros de un mismo país no son completamente independientes; "
    "los resultados estadísticos se interpretan como evidencia exploratoria."
)

# Filtros en la barra lateral
st.sidebar.header("Filtros")

categoria = st.sidebar.selectbox(
    "Selecciona el nivel de desarrollo:",
    ["Todos"] + sorted(df["Status"].dropna().unique())
)

vida_min = float(df[vida_col].min())
vida_max = float(df[vida_col].max())

rango_vida = st.sidebar.slider(
    "Selecciona el rango de esperanza de vida:",
    min_value=vida_min,
    max_value=vida_max,
    value=(vida_min, vida_max),
    step=0.1
)

# Aplicar filtros a las visualizaciones exploratorias
df_filtrado = df.copy()

if categoria != "Todos":
    df_filtrado = df_filtrado[df_filtrado["Status"] == categoria]

df_filtrado = df_filtrado[
    (df_filtrado[vida_col] >= rango_vida[0]) &
    (df_filtrado[vida_col] <= rango_vida[1])
]

# Métricas principales: resultados generales, no afectados por los filtros
desarrollados = df.loc[df["Status"] == "Developed", vida_col].dropna()
en_desarrollo = df.loc[df["Status"] == "Developing", vida_col].dropna()

prom_desarrollados = desarrollados.mean()
prom_en_desarrollo = en_desarrollo.mean()
brecha = prom_desarrollados - prom_en_desarrollo

promedio_anual_general = df.groupby("Year")[vida_col].mean()
prom_2000 = promedio_anual_general.loc[2000]
prom_2015 = promedio_anual_general.loc[2015]
cambio_periodo = prom_2015 - prom_2000

st.header("Indicadores clave")

m1, m2, m3, m4 = st.columns(4)
m1.metric("Promedio desarrollados", f"{prom_desarrollados:.2f} años")
m2.metric("Promedio en desarrollo", f"{prom_en_desarrollo:.2f} años")
m3.metric("Brecha promedio", f"{brecha:.2f} años")
m4.metric("Cambio 2000–2015", f"+{cambio_periodo:.2f}".replace(".", ",") + " años")

st.caption(
    "Estas métricas resumen el conjunto de datos completo con esperanza de vida válida. "
    "Los filtros de la barra lateral se aplican a los gráficos y a la exploración de registros."
)

st.divider()
st.header("Visualizaciones principales")

# Gráfico 1: Escolaridad y esperanza de vida
st.subheader("1. Escolaridad y esperanza de vida")

datos_escolaridad = df_filtrado.dropna(subset=["Schooling", vida_col])

fig1, ax1 = plt.subplots(figsize=(8, 4.5))
sns.scatterplot(
    data=datos_escolaridad,
    x="Schooling",
    y=vida_col,
    hue="Status",
    palette={"Developed": "#F28E2B", "Developing": "#4E79A7"},
    alpha=0.65,
    ax=ax1
)
ax1.set_xlabel("Escolaridad (años)")
ax1.set_ylabel("Esperanza de vida (años)")
ax1.set_title("Relación entre escolaridad y esperanza de vida")
st.pyplot(fig1, use_container_width=True)
plt.close(fig1)

# Correlación global calculada con pares completos
datos_corr = df_original.dropna(subset=["Schooling", vida_col])
r_escolaridad, p_corr = pearsonr(datos_corr["Schooling"], datos_corr[vida_col])

st.caption(
    f"Conclusión: se observa una relación positiva entre escolaridad y esperanza de vida "
    f"(correlación de Pearson r = {r_escolaridad:.3f}, n = {len(datos_corr):,} pares válidos). "
    "La asociación no demuestra que la escolaridad por sí sola cause una mayor esperanza de vida."
)

# Gráfico 2: Comparación por estatus
st.subheader("2. Comparación de esperanza de vida por nivel de desarrollo")

fig2, ax2 = plt.subplots(figsize=(8, 4.5))
sns.boxplot(
    data=df_filtrado,
    x="Status",
    y=vida_col,
    palette={"Developed": "#F28E2B", "Developing": "#4E79A7"},
    ax=ax2
)
ax2.set_xlabel("Nivel de desarrollo")
ax2.set_ylabel("Esperanza de vida (años)")
ax2.set_title("Distribución por nivel de desarrollo")
st.pyplot(fig2, use_container_width=True)
plt.close(fig2)

st.caption(
    f"Conclusión: en el conjunto completo, la esperanza de vida promedio es "
    f"{prom_desarrollados:.2f} años en países desarrollados y "
    f"{prom_en_desarrollo:.2f} en países en desarrollo, con una brecha de "
    f"{brecha:.2f} años. El boxplot permite observar también la dispersión de los registros."
)

# Gráfico 3: Evolución temporal
st.subheader("3. Evolución de la esperanza de vida entre 2000 y 2015")

promedio_anual = (
    df_filtrado.groupby(["Year", "Status"])[vida_col]
    .mean()
    .reset_index()
)

fig3, ax3 = plt.subplots(figsize=(8, 4.5))
sns.lineplot(
    data=promedio_anual,
    x="Year",
    y=vida_col,
    hue="Status",
    palette={"Developed": "#F28E2B", "Developing": "#4E79A7"},
    marker="o",
    ax=ax3
)
ax3.set_xlabel("Año")
ax3.set_ylabel("Esperanza de vida promedio (años)")
ax3.set_title("Evolución por nivel de desarrollo")
ax3.legend(title="Nivel de desarrollo")
st.pyplot(fig3, use_container_width=True)
plt.close(fig3)

st.caption(
    "Conclusión: entre 2000 y 2015, la esperanza de vida promedio "
    "aumentó en ambos grupos de países. Los países desarrollados "
    "mantuvieron valores superiores a los países en desarrollo durante "
    "todo el periodo. Esta diferencia se observa de manera sostenida, "
    "aunque ambos grupos presentan una tendencia creciente."
)

# Validación estadística
st.divider()
st.header("Validación estadística")

st.subheader("¿Existe una diferencia en la esperanza de vida según el nivel de desarrollo?")

t_stat, p_value = ttest_ind(
    desarrollados,
    en_desarrollo,
    equal_var=False
)

c1, c2, c3, c4 = st.columns(4)
c1.metric("Estadístico t de Welch", f"{t_stat:.2f}")
c2.metric("Valor p", "< 0.001" if p_value < 0.001 else f"{p_value:.4f}")
c3.metric("Grupo desarrollado", f"n = {len(desarrollados):,}")
c4.metric("Grupo en desarrollo", f"n = {len(en_desarrollo):,}")

st.write(
    f"La prueba t de Welch compara los promedios de los dos grupos. "
    f"El resultado (t = {t_stat:.2f}, p < 0.001) indica una diferencia estadísticamente "
    "significativa en la esperanza de vida promedio entre los grupos analizados."
)

st.caption(
    "Nota metodológica: aunque Welch no requiere asumir varianzas iguales, "
    "la estructura longitudinal del dataset implica observaciones repetidas por país. "
    "Por eso, la prueba se considera una guía exploratoria y no una validación definitiva "
    "de diferencias entre países."
)

# Hallazgos principales
st.divider()
st.header("Hallazgos principales")

st.subheader("¿Qué analicé?")
st.write(
    f"Analicé la esperanza de vida y algunos indicadores relacionados con la salud, "
    f"la educación y el desarrollo en {n_paises_originales} países durante 2000–2015. "
    f"El archivo contiene {n_registros_originales:,} registros; para los análisis de "
    f"esperanza de vida se utilizaron {n_registros_validos:,} registros válidos."
)

st.subheader("¿Qué encontré?")
st.write(
    f"Los países desarrollados registran una esperanza de vida promedio de "
    f"{prom_desarrollados:.2f} años, frente a {prom_en_desarrollo:.2f} años "
    f"en los países en desarrollo. La brecha promedio es de {brecha:.2f} años "
    f"(Welch: t = {t_stat:.2f}, p < 0.001)."
)
st.write(
    f"Además, el promedio general aumentó de {prom_2000:.2f} años en 2000 "
    f"a {prom_2015:.2f} años en 2015, una diferencia de {cambio_periodo:.2f} años."
)

st.subheader("¿Qué significa?")
st.write(
    f"Se encontró una relación positiva entre escolaridad y esperanza de vida "
    f"(r = {r_escolaridad:.3f}, n = {len(datos_corr):,} pares válidos). "
    "También se observa una diferencia entre los grupos por nivel de desarrollo. "
    "Estas asociaciones no permiten afirmar que un solo factor cause una mayor esperanza de vida."
)

st.subheader("¿Qué se recomendaría?")
st.write(
    "Se recomienda continuar fortaleciendo las acciones relacionadas con la salud y la educación, "
    "y prestar atención a las diferencias entre países para identificar oportunidades de mejorar "
    "las condiciones de vida. Los resultados pueden orientar nuevas preguntas, pero deben "
    "interpretarse considerando que cada país aparece en varios años y que las observaciones "
    "no son completamente independientes."
)

st.caption(
    "Los hallazgos corresponden al análisis exploratorio del conjunto de datos. "
    "Los filtros permiten explorar los registros, pero no modifican las conclusiones generales."
)

# Exploración complementaria
with st.expander("Exploración complementaria: histograma y tabla de registros"):
    st.subheader("Distribución de la esperanza de vida")

    fig4, ax4 = plt.subplots(figsize=(8, 4))
    sns.histplot(
        data=df_filtrado,
        x=vida_col,
        bins=25,
        kde=True,
        ax=ax4
    )
    ax4.set_xlabel("Esperanza de vida (años)")
    ax4.set_ylabel("Cantidad de registros")
    ax4.set_title("Distribución de la esperanza de vida")
    st.pyplot(fig4, use_container_width=True)
    plt.close(fig4)

    st.subheader("Datos según los filtros seleccionados")
    st.write(f"Registros visibles con los filtros actuales: {len(df_filtrado):,}")
    st.dataframe(df_filtrado, use_container_width=True)
