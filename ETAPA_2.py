mascara = (df_limpio[columnas_tiempo].notna().all(axis=1)
           & df_limpio.duplicated(subset=columnas_tiempo, keep=False))
registros_conflictivos = df_limpio.loc[mascara].copy()
df_limpio = df_limpio.loc[~mascara].copy()
n_conflictos = len(registros_conflictivos)
print('\n2.3. Duplicados exactos:', n_duplicados)
print('Filas con horas conflictivas:', n_conflictos)

# 2.4. CORRECCIÓN DE TIPOS Y FECHAS
# Mantener la hora LST original de NASA POWER.
t = df_limpio[columnas_tiempo]
validos = (t.notna().all(axis=1) & t.mod(1).eq(0).all(axis=1)
           & t['YEAR'].between(2024, 2025) & t['MO'].between(1, 12)
           & t['DY'].between(1, 31) & t['HR'].between(0, 23))
fecha = pd.Series(pd.NaT, index=df_limpio.index, dtype='datetime64[ns]')
fecha.loc[validos] = pd.to_datetime(t.loc[validos].rename(columns={
    'YEAR': 'year', 'MO': 'month', 'DY': 'day', 'HR': 'hour'
}), errors='coerce')
validos = fecha.notna() & fecha.between(inicio, fin)
registros_fecha_invalida = df_limpio.loc[~validos].copy()
n_fechas_invalidas = len(registros_fecha_invalida)
df_limpio = df_limpio.loc[validos].copy()
df_limpio['fecha'] = fecha.loc[validos]
for col in columnas_tiempo:
    df_limpio[col] = df_limpio[col].astype('int64')
for col in variables_clima:
    df_limpio[col] = df_limpio[col].astype('float64')
df_limpio = df_limpio.sort_values('fecha').reset_index(drop=True)

# Verificar todas las horas, incluido el año bisiesto 2024.
horas_esperadas = pd.date_range(inicio, fin, freq='h')
horas_ausentes = horas_esperadas.difference(pd.DatetimeIndex(df_limpio['fecha']))
cobertura = 100 * (len(horas_esperadas) - len(horas_ausentes)) / len(horas_esperadas)
print('\n2.4. Fechas inválidas:', n_fechas_invalidas)
print('Horas esperadas:', len(horas_esperadas))
print('Horas ausentes:', len(horas_ausentes))
print(f'Cobertura temporal: {cobertura:.2f}%')
print(df_limpio.dtypes)

# 2.5. VALIDACIÓN DE RANGOS FÍSICOS
reglas = {'T2M': df_limpio['T2M'] < -273.15,
          'RH2M': ~df_limpio['RH2M'].between(0, 100)}
for col in variables_clima[2:]:
    reglas[col] = df_limpio[col] < 0
inconsistencias = {}
auditoria = []
for col, regla in reglas.items():
    mascara = regla & df_limpio[col].notna()
    inconsistencias[col] = int(mascara.sum())
    auditoria.append(pd.DataFrame({'fecha': df_limpio.loc[mascara, 'fecha'],
                                   'variable': col,
                                   'valor_original': df_limpio.loc[mascara, col]}))
    df_limpio.loc[mascara, col] = np.nan
registros_inconsistentes = pd.concat(auditoria, ignore_index=True)
revision_fisica = pd.DataFrame({'Mínimo válido': df_limpio[variables_clima].min(),
                               'Máximo válido': df_limpio[variables_clima].max(),
                               'Inconsistencias': pd.Series(inconsistencias)})
print('\n2.5. Revisión física:\n', revision_fisica.round(2).to_string())

# 2.5.1. VALORES ATÍPICOS: RANGO INTERCUARTÍLICO
clima = df_limpio[variables_clima]
Q1, Q3 = clima.quantile(0.25), clima.quantile(0.75)
RIC = Q3 - Q1
lim_inf, lim_sup = Q1 - 1.5 * RIC, Q3 + 1.5 * RIC
atipicos = clima.lt(lim_inf) | clima.gt(lim_sup)
revision_atipicos = pd.DataFrame({'Q1': Q1, 'Q3': Q3, 'RIC': RIC,
    'Límite inferior': lim_inf, 'Límite superior': lim_sup,
    'Cantidad de atípicos': atipicos.sum(),
    'Porcentaje (%)': 100 * atipicos.sum() / clima.count().replace(0, np.nan)})
print('\nAnálisis de atípicos:\n', revision_atipicos.round(2).to_string())
# Los valores extremos físicamente válidos NO se eliminan.

# 2.5.2. DIAGRAMAS DE CAJA Y BIGOTES
unidades = ['°C', '%', 'm/s', 'Wh/m²', 'Adimensional', 'mm/h']
fig, ejes = plt.subplots(2, 3, figsize=(15, 8), constrained_layout=True)
for ax, col, unidad in zip(ejes.flat, variables_clima, unidades):
    ax.boxplot(clima[col].dropna(), patch_artist=True)
    ax.set_title(col, fontsize=10)
    ax.set_ylabel(unidad)
    ax.set_xticks([])
    ax.grid(axis='y', alpha=0.3)
fig.suptitle('Machachi 2024-2025: análisis de valores atípicos')
fig.savefig(CARPETA_GRAFICOS / 'valores_atipicos_etapa2.png', dpi=300)
plt.show()
plt.close(fig)

# 2.6. REGISTRO DE DECISIONES DE LIMPIEZA
registro_limpieza = pd.DataFrame([
    ['NaN originales', int(faltantes['NaN originales'].sum()), 'Conservar como NaN', 'No inventar datos'],
    ['Código -999', int(faltantes['Código -999'].sum()), 'Convertir a NaN', 'Código de ausencia NASA'],
    ['No numéricos o infinitos', int(faltantes['No numéricos'].sum() + faltantes['Infinitos'].sum()), 'Convertir a NaN', 'No son mediciones utilizables'],
    ['Duplicados exactos', n_duplicados, 'Conservar una copia', 'Evitar doble conteo'],
    ['Filas horarias conflictivas', n_conflictos, 'Separar', 'No elegir arbitrariamente'],
    ['Fechas inválidas', n_fechas_invalidas, 'Separar', 'Coherencia temporal'],
    ['Horas ausentes', len(horas_ausentes), 'Registrar', 'No inventar horas'],
    ['Inconsistencias físicas (celdas)', sum(inconsistencias.values()), 'Convertir a NaN', 'Límites físicos'],
    ['Atípicos estadísticos (celdas)', int(atipicos.sum().sum()), 'Conservar', 'Pueden ser eventos reales']
], columns=['Problema', 'Cantidad', 'Decisión', 'Justificación'])
print('\n2.6. Registro de decisiones:\n', registro_limpieza.to_string(index=False))

# 2.7. RESUMEN Y EXPORTACIÓN
assert df_limpio['fecha'].is_unique
assert df_limpio['fecha'].is_monotonic_increasing
assert not df_limpio[columnas_requeridas].eq(-999).any().any()
assert len(df_limpio) + n_duplicados + n_conflictos + n_fechas_invalidas == filas_iniciales
resumen_calidad = pd.DataFrame({'Indicador': [
    'Filas iniciales', 'Filas finales', 'Filas separadas o eliminadas',
    'Columnas finales', 'Horas ausentes', 'Cobertura (%)',
    'Celdas faltantes finales', 'Datos conservados (%)'],
    'Resultado': [filas_iniciales, len(df_limpio), filas_iniciales-len(df_limpio),
    df_limpio.shape[1], len(horas_ausentes), round(cobertura, 2),
    int(df_limpio.isna().sum().sum()), round(100*len(df_limpio)/filas_iniciales, 2)]})
print('\n2.7. Resumen final:\n', resumen_calidad.to_string(index=False))
print('\nEstadísticas finales:\n', clima.describe().T.round(2).to_string())

archivo_limpio = CARPETA_DATOS / 'nasa_power_machachi_limpio_2024_2025.csv'
df_limpio.to_csv(archivo_limpio, index=False)
for nombre, tabla in {
    'registro_limpieza': registro_limpieza, 'resumen_calidad': resumen_calidad,
    'duplicados_exactos': registros_duplicados, 'conflictos_horarios': registros_conflictivos,
    'fechas_invalidas': registros_fecha_invalida, 'inconsistencias_fisicas': registros_inconsistentes,
    'horas_ausentes': pd.DataFrame({'fecha': horas_ausentes})
}.items():
    tabla.to_csv(CARPETA_DATOS / f'{nombre}_etapa2.csv', index=False)
for nombre, tabla in {'revision_atipicos': revision_atipicos,
                      'revision_fisica': revision_fisica, 'revision_faltantes': faltantes}.items():
    tabla.to_csv(CARPETA_DATOS / f'{nombre}_etapa2.csv', index_label='Variable')
print('\nDataset limpio guardado en:', archivo_limpio)
