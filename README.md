# Análisis estadístico de datos climáticos y su impacto en el ganado lechero en Machachi

Curso: Samsung Innovation Campus – Módulo de Python (Ecuador 2026)  
Sección: ECB


---

## 👥 Integrantes del Grupo
- Anderson Lara
- Alan Cruz
- Carlos Vega
- Ana Gordillo
- Helen Cruz

---

## 📝 Descripción del Proyecto

Entender qué variables climáticas afecta, y en qué medida, de manera directa al ganado lechero y a su entorno. Determinar que relación tienen estas variables y qué implicaciones tienen a mediano y largo plazo en la producción lechera en Machachi.
---

## ⚙️ Instrucciones de Instalación y Ejecución

### Requisitos
- Python 3.11+
- Librerías: incluidas en requirements.txt
- VS Code con la extensión de Jupyter

---

### 🪜 Pasos de Ejecución

1. Clonar el repositorio o ubicarte en la carpeta del proyecto:
   ```bash
   git clone https://github.com/fundestpuente/SIC26-Analisis-datos-climaticos-y-su-impacto-en-el-ganado-lechero-.git

   cd estres-termico-ganado-machachi
   ```

2. Instalar dependencias:
   ```bash
   pip install -r requirements.txt
      ```

3. Abrir el notebook principal:
   ```bash
   jupyter notebook main.ipynb
      ```
   o directamente desde VS Code con la extensión de Jupyter.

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
 
---

## ✅ Herramientas Implementadas
- Lenguaje: Python 3.13+
- Librerías principales: pandas, numpy, matplotlib, seaborn
- Otras herramientas: Jupyter Notebook / VS Code, Git + GitHub

---

## 🌱 Impacto del Proyecto
