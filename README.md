# Análisis estadístico de datos climáticos y su impacto en el ganado lechero en Machachi

**Curso:** Samsung Innovation Campus – Módulo de Python (Ecuador 2026)  
**Sección:** ECB

---

## 👥 Integrantes del Grupo
- Anderson Lara
- Alan Cruz
- Carlos Vega
- Ana Gordillo
- Helen Cruz

---

## 📝 Descripción del Proyecto

Este proyecto cuantifica la exposición al estrés térmico del ganado lechero en **Machachi (cantón Mejía, Pichincha)** a partir de datos climáticos horarios de **2024 y 2025**. En la Sierra ecuatoriana —que aporta el **77,6 %** de la leche del país— el aire suele percibirse fresco, pero la intensa radiación solar del mediodía combinada con vientos débiles genera estrés térmico oculto que puede reducir el consumo de alimento y la producción de leche hasta en un **30 %**.

Mediante el cálculo del **Índice de Temperatura y Humedad (THI)** y el **THI ajustado por radiación solar y viento** (*Mader et al., 2006*), el análisis identifica con precisión en qué meses y franjas horarias se concentra el riesgo, ofreciendo evidencia práctica para optimizar los horarios de pastoreo y priorizar la inversión en sistemas de sombra.

---

## 📊 Fuente de Datos y Metodología

- **Fuente:** [NASA POWER](https://power.larc.nasa.gov/) (Hourly API v2.10.5 — NASA Langley Research Center), combinando datos de reanálisis **MERRA-2** (temperatura, humedad, viento y precipitación) y satelitales **CERES SYN1deg** (radiación solar e índice UV).
- **Cobertura:** 17.544 registros horarios completos (1 de enero de 2024 al 31 de diciembre de 2025, hora local UTC-5), sin datos faltantes ni duplicados.
- **Coordenada de estudio:** Latitud `-0.51`, Longitud `-78.57` (altitud promedio de la celda MERRA-2: `2.501,19 m`).
- **Flujo de trabajo:**
  1. Extracción automatizada desde la API de NASA POWER y registro de metadatos.
  2. Auditoría de calidad y limpieza (verificación de nulos, códigos `-999`, duplicados y consistencia física).
  3. Ingeniería de variables (`THI`, `THI_ajustado`, clasificación de niveles de riesgo y escalamiento Min-Max).
  4. Análisis estadístico descriptivo, comparaciones interanuales/horarias y visualización de hallazgos.

---

## 🔎 Principales Hallazgos

- **Riesgo oculto al medir solo temperatura:** Con el THI base ($\ge 68$) se registran apenas **344 horas** de estrés; al incorporar radiación solar y viento con el umbral de $THI_{ajustado} \ge 72$, el riesgo asciende a **1.052 horas** repartidas en **354 de 731 días** (promedio de **2,97 horas** por día afectado). El **71,5 %** de esas horas (752) ocurre con un THI base inferior a 68.
- **Estacionalidad predecible:** **Septiembre (161 h), mayo (146 h), agosto (121 h) y julio (119 h)** concentran la mayor exposición, con un patrón consistente entre 2024 y 2025 (correlación de Spearman de **0,77**).
- **Franja crítica definida:** El **95,7 %** de las horas con estrés ocurre entre las **10:00 y las 14:59**, mientras que el rango de **16:00 a 08:59** no registró ningún episodio de estrés en los dos años evaluados.
- **La radiación solar es el factor determinante:** En un escenario teórico sin aporte solar directo, las horas de estrés caerían de **1.052 a solo 27** (**-97,4 %**), demostrando que proveer sombra es la medida preventiva más efectiva.

---

## ⚙️ Instrucciones de Instalación y Ejecución

### Requisitos
- Python 3.11+
- Librerías: `pandas`, `numpy`, `matplotlib`, `seaborn`, `requests`, `scikit-learn`, `scipy` (o mediante `requirements.txt` si está incluido en tu entorno)
- Jupyter Notebook o VS Code con la extensión de Jupyter

### 🪜 Pasos de Ejecución

1. Clonar el repositorio y entrar a la carpeta del proyecto:
   ```bash
   git clone [https://github.com/fundestpuente/SIC26-Analisis-datos-climaticos-y-su-impacto-en-el-ganado-lechero-.git](https://github.com/fundestpuente/SIC26-Analisis-datos-climaticos-y-su-impacto-en-el-ganado-lechero-.git)
   cd SIC26-Analisis-datos-climaticos-y-su-impacto-en-el-ganado-lechero-
   ```

2. Instalar las dependencias:
   ```bash
   pip install pandas numpy matplotlib seaborn requests scikit-learn scipy
   ```
   *(Si dispones del archivo `requirements.txt`, también puedes ejecutar `pip install -r requirements.txt`.)*

3. Ubicarse en la carpeta `notebook/` y abrir el cuaderno principal:
   ```bash
   cd notebook
   jupyter notebook Proyecto.ipynb
   ```
   También puedes abrir `notebook/Proyecto.ipynb` directamente desde VS Code con la extensión de Jupyter.

---

## 📁 Estructura del Proyecto

```text
├── notebook/
│   ├── data/
│   │   ├── machachi_estres_termico_horario_limpio_2024_2025.csv
│   │   ├── nasa_power_machachi_horario_2024_2025.csv
│   │   └── registro_descarga.csv
│   ├── graphs/
│   │   ├── 01_THI_horario_meses_criticos.png
│   │   ├── 03_estres_mensual.png
│   │   ├── 03_Horas_estres_mensuales.png
│   │   ├── 04_estres_horario.png
│   │   ├── 04_Factores_ambientales_horarios.png
│   │   └── thi_promedio_horario_minimalista.png
│   └── Proyecto.ipynb
├── .gitignore
└── README.md
```

---

## ✅ Herramientas Implementadas
- **Lenguaje:** Python 3.11+
- **Análisis y procesamiento:** `pandas`, `numpy`, `scikit-learn`, `scipy`
- **Extracción de datos:** `requests` (API REST de NASA POWER)
- **Visualización:** `matplotlib`, `seaborn`
- **Entorno y control de versiones:** Jupyter Notebook, VS Code, Git y GitHub

---

## 🌱 Impacto del Proyecto

- **Impacto productivo y económico:** Ofrece a pequeños y medianos productores de Machachi —una zona con **25.934 cabezas de ganado bovino**— evidencia local y gratuita para reprogramar el pastoreo fuera de la franja de 10:00 a 14:59 y focalizar la inversión en sombra y agua antes de mayo y septiembre, reduciendo pérdidas prevenibles en la producción de leche.
- **Bienestar animal:** Permite anticipar los días críticos (casi la mitad del año) y disminuir la carga calórica por radiación solar directa sobre el hato lechero mediante un calendario preventivo de manejo.
- **Apoyo a la asistencia técnica local:** Sirve como insumo replicable para asociaciones ganaderas y técnicos del Ministerio de Agricultura, Ganadería y Pesca; al parametrizar únicamente la latitud, longitud y fechas en el notebook, el análisis puede extenderse fácilmente a otras parroquias lecheras de la Sierra.
- **Toma de decisiones basada en datos:** Sustituye la gestión reactiva por monitoreo climático horario, evidenciando que en zonas de altura la radiación solar y el viento pesan más que la temperatura del aire por sí sola.

---

## ⚠️ Limitaciones y Atribución

- **Limitaciones:** El dataset no incluye registros de producción real de leche por finca, por lo que se cuantifica la exposición al riesgo climático y no la pérdida económica exacta. Además, los datos provienen de grillas satelitales y de reanálisis (con una altitud promedio ~400 m inferior a la parroquia), y el periodo de dos años (2024–2025) refleja la variabilidad reciente pero no constituye una serie climatológica de largo plazo.
- **Atribución:** Los datos meteorológicos utilizados en este proyecto fueron obtenidos a través del programa **NASA Langley Research Center (LaRC) POWER Project**, financiado por el Programa de Ciencias Aplicadas de la NASA.