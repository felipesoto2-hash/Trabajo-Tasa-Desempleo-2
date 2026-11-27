# Monitor de Coyuntura y Proyección del Desempleo en Chile

**Trabajo Final — Ciencia de Datos para Economía (ICO09425)**  
**Universidad Diego Portales — Segundo semestre de 2026**

## 1. Descripción del proyecto

Este proyecto analiza la evolución de la tasa de desempleo nacional en Chile y su relación con distintas variables macroeconómicas, particularmente el Indicador Mensual de Actividad Económica (Imacec) y la Tasa de Política Monetaria (TPM).

El trabajo desarrolla un proceso completo de ciencia de datos para la economía:

1. Extracción de información mediante APIs oficiales.
2. Almacenamiento de indicadores económicos en una base de datos SQLite.
3. Consultas y procesamiento mediante SQL.
4. Análisis exploratorio y econométrico en Python.
5. Estimación y evaluación de modelos de pronóstico.
6. Construcción de un dashboard de coyuntura y proyección.

El análisis utiliza información oficial disponible hasta agosto de 2026 y presenta una proyección de la tasa de desempleo hasta agosto de 2027.

## 2. Pregunta de investigación

**¿En qué medida la Tasa de Política Monetaria (TPM) permite anticipar cambios en el desempleo chileno, una vez considerada la actividad económica (Imacec) y la propia persistencia del desempleo?**

### Objetivo general

Analizar la evolución del desempleo nacional en Chile y evaluar la capacidad predictiva de distintos modelos econométricos.

### Objetivos específicos

- Caracterizar la evolución histórica del desempleo nacional.
- Examinar su relación con la actividad económica y la política monetaria.
- Evaluar la persistencia y estacionalidad de la serie.
- Estimar modelos SARIMA y una regresión dinámica OLS.
- Comparar su desempeño frente a un benchmark ingenuo.
- Elaborar una proyección del desempleo a doce meses.
- Presentar los resultados mediante un dashboard desarrollado en Python.

## 3. Fuentes de información

El proyecto utiliza información de fuentes oficiales.

| Fuente | Indicadores | Acceso |
|---|---|---|
| Banco Central de Chile (BCCh) | Desempleo nacional y por sexo, Imacec, TPM, IPC, ocupación, fuerza de trabajo y otros indicadores | API SIETE |
| Instituto Nacional de Estadísticas (INE) | Estadísticas de la Encuesta Nacional de Empleo (ENE) | INE Chile |
| Federal Reserve Bank of St. Louis | Tasa Fed Funds, IPC y desempleo de Estados Unidos | FRED API |

### Enlaces oficiales

- Banco Central de Chile: https://si3.bcentral.cl/Siete/es/Siete/API
- Instituto Nacional de Estadísticas: https://www.ine.gob.cl/
- FRED: https://fred.stlouisfed.org/

El catálogo del proyecto considera 15 series económicas, definidas en el archivo `src/config.py`.

La variable objetivo es la **Tasa de desocupación nacional**, expresada en porcentaje.

## 4. Estructura del repositorio

```text
Trabajo-Tasa-Desempleo-2/
│
├── README.md
├── requirements.txt
├── .env.example
├── .gitignore
│
├── src/
│   ├── config.py
│   ├── extraccion.py
│   ├── carga_db.py
│   └── exportar_powerbi.py
│
├── sql/
│   ├── 01_esquema.sql
│   └── 02_consultas_ejemplo.sql
│
├── notebooks/
│   ├── 01_pipeline_datos.ipynb
│   ├── 02_analisis_ejemplo.ipynb
│   └── 03_analisis_coyuntura_desempleo.ipynb
│
├── dashboard/
│   └── dashboard_desempleo.png
│
└── data/
    └── coyuntura.db
```

### Descripción de los componentes

**src/config.py**

Contiene la configuración del proyecto, las rutas de almacenamiento y el catálogo de series económicas.

**src/extraccion.py**

Permite obtener información desde las APIs oficiales del Banco Central de Chile y FRED.

**src/carga_db.py**

Crea y actualiza la base de datos SQLite utilizando las series descargadas.

**sql/01_esquema.sql**

Define la estructura relacional de la base de datos.

**sql/02_consultas_ejemplo.sql**

Contiene consultas que utilizan JOIN, GROUP BY y funciones de ventana.

**notebooks/03_analisis_coyuntura_desempleo.ipynb**

Es el notebook principal del trabajo final. Contiene el análisis exploratorio, los modelos econométricos, las validaciones, la evaluación fuera de muestra y las proyecciones.

**dashboard/dashboard_desempleo.png**

Contiene el dashboard final generado con Python.

El archivo `exportar_powerbi.py` pertenece al desarrollo de hitos anteriores. El dashboard utilizado para el trabajo final está desarrollado en Python.

## 5. Instalación del proyecto

### 5.1. Requisitos

Se requiere:

- Python 3.10 o superior.
- Git.
- Visual Studio Code o Jupyter Notebook.
- Conexión a Internet para descargar los datos.
- Credenciales personales de las APIs utilizadas.

### 5.2. Clonar el repositorio

Desde una terminal:

```powershell
git clone https://github.com/carriequiroz-hue/Trabajo-Tasa-Desempleo-2.git
```

Ingresar a la carpeta del proyecto:

```powershell
cd Trabajo-Tasa-Desempleo-2
```

Mientras los cambios del Hito 3 no estén integrados en la rama principal, se debe seleccionar:

```powershell
git switch hito3-felipe
```

Una vez integrados los cambios a `main`, este último paso dejará de ser necesario.

### 5.3. Crear el entorno virtual

En Windows:

```powershell
py -m venv .venv
```

Activar el entorno:

```powershell
.\.venv\Scripts\Activate.ps1
```

Instalar las dependencias:

```powershell
python -m pip install -r requirements.txt
```

Las principales bibliotecas utilizadas son:

- pandas
- numpy
- requests
- python-dotenv
- SQLAlchemy
- matplotlib
- statsmodels
- scikit-learn
- jupyter

## 6. Configuración de credenciales

El proyecto utiliza APIs que requieren credenciales personales.

Se debe crear un archivo `.env` a partir de `.env.example`.

En PowerShell:

```powershell
Copy-Item .env.example .env
```

La plantilla utiliza las siguientes variables:

```dotenv
BCCH_USUARIO=usuario_personal
BCCH_PASSWORD=contrasena_personal
FRED_API_KEY=clave_personal
```

Algunas versiones del código de extracción también reconocen los nombres `BCCH_USER` y `BCCH_TOKEN`. Es importante verificar la compatibilidad entre las variables del archivo `.env` y las utilizadas en `src/extraccion.py`.

**Por seguridad, nunca deben publicarse credenciales, contraseñas ni tokens en GitHub.**

El archivo `.env` debe mantenerse excluido mediante `.gitignore`.

## 7. Extracción y almacenamiento de datos

### 7.1. Descargar datos reales

Con el entorno virtual activado, ejecutar desde la carpeta principal:

```powershell
python src/carga_db.py --desde 2010-01-01 --hasta 2026-08-31
```

Este procedimiento:

1. Consulta las APIs oficiales.
2. Descarga los indicadores económicos.
3. Crea o verifica las tablas de SQLite.
4. Inserta y actualiza las observaciones.
5. Almacena los resultados en `data/coyuntura.db`.

La base de datos contiene tres tablas principales:

- `temas`: clasificación temática de los indicadores.
- `series`: catálogo de indicadores económicos.
- `observaciones`: valores registrados para cada serie y fecha.

### 7.2. Fecha de corte

Se utiliza el 31 de agosto de 2026 como fecha de corte para reproducir el período de análisis.

Una nueva descarga podría generar pequeñas diferencias debido a revisiones de las estadísticas oficiales.

### 7.3. Consideraciones de reproducibilidad

El archivo SQLite se genera localmente y no se almacena en GitHub.

Cada integrante debe configurar sus credenciales y ejecutar el proceso de extracción y carga.

Es importante comprobar que las series necesarias se hayan descargado correctamente, porque el proceso puede continuar aunque alguna API presente errores.

El modo `--demo` utiliza datos sintéticos y no debe emplearse para respaldar los resultados económicos del trabajo final.

## 8. Análisis exploratorio

El análisis considera información histórica del desempleo nacional desde marzo de 2010 hasta agosto de 2026.

Se estudian:

- Evolución de la tasa de desempleo nacional.
- Diferencias entre desempleo masculino y femenino.
- Comportamiento de la actividad económica.
- Variación interanual del Imacec.
- Evolución de la TPM.
- Correlaciones con rezagos macroeconómicos.
- Persistencia temporal y estacionalidad.

Las correlaciones exploratorias se calculan utilizando el período de entrenamiento para evitar seleccionar rezagos con información del conjunto de evaluación.

Estas relaciones estadísticas no deben interpretarse automáticamente como efectos causales.

## 9. Modelos econométricos

Se estiman modelos con distintas características para comparar su capacidad predictiva.

### 9.1. Benchmark ingenuo

Se utiliza un modelo de paseo aleatorio, que pronostica para cada mes el último valor de desempleo observado.

Este modelo sirve como referencia para determinar si los métodos econométricos aportan mejoras predictivas.

### 9.2. Modelo SARIMA original

Especificación:

**SARIMA(1,1,1) × (1,0,1)₁₂**

El modelo incorpora:

- Persistencia temporal.
- Diferenciación de primer orden.
- Componentes autorregresivos.
- Medias móviles.
- Estacionalidad anual.

### 9.3. Modelo SARIMA alternativo MA2

Especificación:

**SARIMA(1,1,2) × (1,0,1)₁₂**

Esta alternativa incorpora un término adicional de medias móviles.

Se compararon especificaciones mediante el criterio AIC y pruebas de autocorrelación residual.

El modelo MA2 presentó mejores diagnósticos que la especificación original entre los candidatos analizados.

### 9.4. Regresión dinámica OLS

Se estima una regresión que incluye:

- Desempleo del mes anterior.
- Variación interanual del Imacec rezagada tres meses.
- TPM rezagada doce meses.

La regresión permite estudiar asociaciones entre el desempleo y sus posibles determinantes macroeconómicos.

Los coeficientes no deben interpretarse como efectos causales identificados.

## 10. Evaluación fuera de muestra

Para evaluar los modelos se utiliza una separación cronológica.

| Muestra | Período | Observaciones |
|---|---|---:|
| Entrenamiento | Marzo 2010 – Febrero 2025 | 180 |
| Evaluación | Marzo 2025 – Agosto 2026 | 18 |

Se calculan dos métricas:

**RMSE:** raíz del error cuadrático medio.

**MAE:** error absoluto medio.

Ambas métricas se expresan en puntos porcentuales de la tasa de desocupación.

### 10.1. Pronósticos de un mes hacia adelante

Se utiliza un procedimiento de evaluación con origen móvil.

Cada modelo pronostica un mes, después se incorpora la observación real y se continúa al siguiente mes.

Los parámetros SARIMA permanecen fijos durante la evaluación.

### Resultados

| Modelo | RMSE (pp) | MAE (pp) |
|---|---:|---:|
| Benchmark ingenuo | 0.2261 | 0.1692 |
| SARIMA original | 0.1825 | 0.1289 |
| **SARIMA alternativo MA2** | **0.1535** | **0.1094** |
| Regresión dinámica OLS | 0.2336 | 0.1739 |

### Interpretación

El modelo SARIMA MA2 obtiene los menores errores en la evaluación de pronósticos de un mes.

En comparación con el benchmark ingenuo, reduce aproximadamente:

- 32.1 % el RMSE.
- 35.3 % el MAE.

La regresión OLS no logra superar al benchmark ingenuo en este período.

Estos resultados respaldan la utilidad de la dinámica temporal del desempleo para realizar pronósticos de corto plazo.

## 11. Validación a doce meses

También se realizó una evaluación con un origen fijo.

Se utilizaron únicamente observaciones disponibles hasta febrero de 2025 para pronosticar marzo de 2025 a febrero de 2026, sin incorporar los datos reales intermedios.

### Resultados

| Modelo | RMSE (pp) | MAE (pp) |
|---|---:|---:|
| **Benchmark ingenuo** | **0.3129** | **0.2574** |
| SARIMA alternativo MA2 | 0.3252 | 0.2669 |
| SARIMA original | 0.3788 | 0.3235 |

### Interpretación

En esta evaluación a doce meses, el benchmark ingenuo obtiene el menor error.

Esto demuestra la importancia de distinguir entre:

- Pronósticos de un mes con actualización mensual.
- Pronósticos de doce meses desde un único origen.

El SARIMA MA2 presenta mejores resultados a un mes, pero no supera al benchmark en la evaluación de doce meses realizada.

Esta prueba utiliza un solo origen fijo, por lo que no constituye una evaluación exhaustiva de todos los períodos posibles.

## 12. Diagnósticos estadísticos

Para validar las especificaciones se utilizaron:

### Prueba ADF

Permite evaluar la presencia de una raíz unitaria.

Los resultados del desempleo en entrenamiento fueron:

- Serie en niveles: valor p de 0.1904.
- Primera diferencia: valor p de 0.0025.

Estos resultados son compatibles con utilizar una primera diferencia en la modelación.

### Criterio AIC

Se compararon distintas especificaciones SARIMA.

El SARIMA MA2 obtuvo un AIC inferior al del modelo original dentro del conjunto de candidatos.

### Prueba Ljung-Box

Se utilizó para estudiar la autocorrelación de los residuos.

En el modelo SARIMA MA2, después de excluir 24 residuos iniciales para el diagnóstico, se obtuvieron:

- Rezago 12: valor p de 0.9493.
- Rezago 24: valor p de 0.8461.

No se detectó autocorrelación residual estadísticamente significativa en esos rezagos bajo dicha prueba.

Esto no garantiza que el modelo sea correcto en todos sus aspectos.

## 13. Proyección del desempleo a doce meses

Después de evaluar los modelos, se reestimó el SARIMA MA2 utilizando todas las observaciones disponibles hasta agosto de 2026.

Se generaron proyecciones para septiembre de 2026 a agosto de 2027.

### Resultados seleccionados

| Mes | Desempleo proyectado | Intervalo de predicción 95 % |
|---|---:|---:|
| Septiembre 2026 | 9.69 % | 9.27 % – 10.10 % |
| Diciembre 2026 | 9.39 % | 7.89 % – 10.90 % |
| Marzo 2027 | 9.64 % | 7.48 % – 11.81 % |
| Agosto 2027 | **9.72 %** | **6.76 % – 12.67 %** |

### Interpretación económica

El escenario central mantiene una tasa de desempleo relativamente elevada durante el horizonte proyectado.

Para agosto de 2027 se estima una tasa cercana al 9.72 %.

Sin embargo, el intervalo de predicción es amplio y refleja una incertidumbre considerable.

La proyección debe interpretarse como un escenario condicionado a los supuestos del modelo y no como un resultado garantizado.

## 14. Dashboard en Python

El proyecto incorpora un dashboard desarrollado con Python y Matplotlib.

El archivo generado se encuentra en:

`dashboard/dashboard_desempleo.png`

El dashboard contiene cuatro paneles:

**Panel 1. Evolución histórica del desempleo**

Presenta el comportamiento de la tasa nacional y destaca la última observación disponible.

**Panel 2. Variación en doce meses**

Muestra los cambios interanuales del desempleo en puntos porcentuales.

**Panel 3. Evaluación de pronósticos**

Compara las observaciones reales con el benchmark ingenuo, los modelos SARIMA y la regresión OLS.

**Panel 4. Proyección a doce meses**

Presenta la trayectoria proyectada por SARIMA MA2 y su intervalo de predicción del 95 %.

### Visualización del dashboard

![Dashboard de desempleo y proyección](dashboard/dashboard_desempleo.png)

El panel se genera desde el notebook principal y se guarda automáticamente al ejecutar sus celdas.

## 15. Interpretación de la política monetaria

Uno de los objetivos del proyecto es evaluar si la TPM permite anticipar cambios en el desempleo.

En la regresión dinámica se obtuvo:

- Coeficiente de la TPM rezagada doce meses: aproximadamente 0.0008.
- Valor p: 0.933.

El coeficiente no resulta estadísticamente significativo bajo la especificación estimada.

Por tanto, no se encuentra evidencia suficiente de que la TPM aporte capacidad explicativa adicional sobre el desempleo una vez consideradas la persistencia de la tasa y la actividad económica.

Este resultado no demuestra que la política monetaria carezca de efectos sobre el mercado laboral.

La transmisión monetaria puede depender de otros canales, plazos y variables que no fueron incorporados en el modelo.

## 16. Limitaciones

El estudio presenta las siguientes limitaciones:

1. La tasa de desempleo del INE se calcula utilizando trimestres móviles, lo que puede generar dependencia temporal entre observaciones.

2. Los modelos SARIMA son univariados y no incorporan directamente nuevos shocks económicos.

3. La regresión OLS no permite identificar efectos causales de la política monetaria.

4. La evaluación de doce meses se realizó con un único origen fijo.

5. Los resultados pueden variar debido a revisiones de datos oficiales.

6. La precisión predictiva disminuye potencialmente a medida que aumenta el horizonte de pronóstico.

7. Los intervalos de predicción dependen de los supuestos estadísticos del modelo.

Estas limitaciones deben considerarse al interpretar los resultados.

## 17. Conclusiones

El análisis permite destacar tres resultados principales.

**Primero**, la tasa de desempleo chilena presenta una elevada persistencia temporal, por lo que su propia trayectoria histórica constituye una fuente importante de información predictiva.

**Segundo**, el modelo SARIMA MA2 obtiene el mejor desempeño en los pronósticos de un mes evaluados. Sin embargo, en la prueba de doce meses con origen fijo, el benchmark ingenuo presenta menores errores.

**Tercero**, la regresión dinámica no encuentra evidencia estadística suficiente de que la TPM rezagada doce meses contribuya significativamente a explicar el desempleo, una vez incorporados el desempleo anterior y el crecimiento del Imacec.

La proyección central del SARIMA MA2 sitúa la tasa de desempleo alrededor del 9.72 % hacia agosto de 2027, aunque con un amplio intervalo de incertidumbre.

El trabajo demuestra la utilidad de integrar datos oficiales, almacenamiento SQL, análisis en Python y validación econométrica para estudiar fenómenos de coyuntura económica.

## 18. Cómo reproducir el análisis

Para reproducir el trabajo:

1. Clonar el repositorio y seleccionar la rama que contiene el Hito 3.
2. Crear y activar un entorno virtual de Python.
3. Instalar las dependencias mediante `requirements.txt`.
4. Configurar las credenciales personales en `.env`.
5. Ejecutar el pipeline de extracción y carga con datos reales.
6. Verificar que se haya creado `data/coyuntura.db`.
7. Abrir `notebooks/03_analisis_coyuntura_desempleo.ipynb`.
8. Seleccionar el intérprete de Python del entorno virtual.
9. Reiniciar el kernel y ejecutar todas las celdas en orden.
10. Revisar las tablas de evaluación, las proyecciones y el dashboard generado.

El proyecto utiliza una arquitectura que permite repetir la extracción, transformación, almacenamiento y análisis de información económica.

## 19. Referencias

- Banco Central de Chile. Base de Datos Estadísticos y API SIETE. https://si3.bcentral.cl/Siete/es/Siete/API

- Instituto Nacional de Estadísticas. Encuesta Nacional de Empleo. https://www.ine.gob.cl/

- Federal Reserve Bank of St. Louis. FRED Economic Data. https://fred.stlouisfed.org/

- Python Software Foundation. Lenguaje de programación Python. https://www.python.org/

- Pandas Development Team. Documentación de Pandas. https://pandas.pydata.org/

- Statsmodels Developers. Documentación de Statsmodels. https://www.statsmodels.org/

- Matplotlib Development Team. Documentación de Matplotlib. https://matplotlib.org/

