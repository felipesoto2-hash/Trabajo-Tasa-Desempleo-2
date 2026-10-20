
"""
Extracción de series económicas desde APIs oficiales.

Fuentes:
- Banco Central de Chile (BCCh)
- FRED (Reserva Federal de St. Louis)

Compatible con config.py y carga_db.py.

Uso desde la raíz del repositorio:
    python src/extraccion.py
    python src/extraccion.py --hasta 2026-08-31

El modo --demo se conserva solo para pruebas.
"""

from __future__ import annotations

import argparse
import os
import sys
from datetime import date

import numpy as np
import pandas as pd
import requests

try:
    import config
except ImportError:
    from src import config


# ==========================================
# 1. CONFIGURACIÓN GENERAL
# ==========================================

URL_BCCH = "https://si3.bcentral.cl/SieteRestWS/SieteRestWS.ashx"

URL_FRED = (
    "https://api.stlouisfed.org/fred/series/observations"
)


# ==========================================
# 2. SEGURIDAD DE CREDENCIALES
# ==========================================

def obtener_token_bcch():
    """Lee el token privado desde .env."""

    return (
        getattr(config, "BCCH_TOKEN", "")
        or os.getenv("BCCH_TOKEN", "")
    )


def enmascarar(texto: str) -> str:
    """Evita mostrar credenciales en errores."""

    secretos = [
        obtener_token_bcch(),
        config.FRED_API_KEY,
        config.BCCH_PASSWORD,
        config.BCCH_USUARIO,
    ]

    for secreto in secretos:
        if secreto:
            texto = texto.replace(secreto, "***")

    return texto


# ==========================================
# 3. FUNCIÓN GENERAL PARA CONSULTAR APIs
# ==========================================

def pedir_json(url: str, params: dict) -> dict:
    """
    Realiza una solicitud HTTP y devuelve JSON.
    Oculta las credenciales si ocurre un error.
    """

    try:
        respuesta = requests.get(
            url,
            params=params,
            timeout=60
        )

        respuesta.raise_for_status()

        contenido = respuesta.json()

        if not isinstance(contenido, dict):
            raise ValueError("Formato JSON inesperado")

        return contenido

    except requests.RequestException as error:
        raise RuntimeError(
            enmascarar(str(error))
        ) from None

    except ValueError:
        raise RuntimeError(
            "La API devolvió una respuesta JSON inválida."
        ) from None


# ==========================================
# 4. EXTRACCIÓN BANCO CENTRAL DE CHILE
# ==========================================

def extraer_serie_bcch(
    codigo: str,
    desde: str = "2010-01-01",
    hasta: str | None = None
) -> pd.DataFrame:
    """
    Descarga una serie económica del Banco Central.

    Devuelve:
        DataFrame con columnas fecha y valor.
    """

    user = os.getenv("BCCH_USER")
    pwd = os.getenv("BCCH_TOKEN")

    if not user or not pwd:
        raise RuntimeError(
            "Faltan credenciales BCCH_USER o BCCH_TOKEN en el archivo .env"
        )

    hasta = hasta or date.today().isoformat()

    parametros = {
        "user": user,
        "pass": pwd,
        "function": "GetSeries",
        "timeseries": codigo,
        "firstdate": desde,
        "lastdate": hasta
    }

    contenido = pedir_json(URL_BCCH, parametros)

    if str(contenido.get("Codigo")) != "0":
        raise ValueError(
            f"La API rechazó la serie {codigo}. "
            f"Código de respuesta: {contenido.get('Codigo')}"
        )

    observaciones = (
        (contenido.get("Series") or {}).get("Obs")
        or []
    )

    if not observaciones:
        raise ValueError(
            f"No se encontraron observaciones para {codigo}"
        )

    # Convertir las observaciones en una tabla
    df = pd.DataFrame(observaciones)

    # Procesar fechas
    df["fecha"] = pd.to_datetime(
        df["indexDateString"],
        format="%d-%m-%Y",
        errors="coerce"
    )

    # Procesar valores
    df["valor"] = pd.to_numeric(
        df["value"],
        errors="coerce"
    )

    # Eliminar registros inválidos
    df = df.dropna(
        subset=["fecha", "valor"]
    )

    # Ordenar por fecha
    df = df.sort_values("fecha")

    # Eliminar fechas repetidas
    df = df.drop_duplicates(
        subset=["fecha"],
        keep="last"
    )

    if df.empty:
        raise ValueError(
            f"No quedaron datos válidos para {codigo}"
        )

    return df[["fecha", "valor"]].reset_index(
        drop=True
    )


# ==========================================
# 5. EXTRACCIÓN FRED
# ==========================================

def extraer_serie_fred(
    codigo: str,
    desde: str = "2010-01-01",
    hasta: str | None = None
) -> pd.DataFrame:
    """
    Descarga series económicas de Estados Unidos
    desde la API de FRED.
    """

    if not config.FRED_API_KEY:
        raise RuntimeError(
            "Falta FRED_API_KEY en el archivo .env"
        )

    hasta = hasta or date.today().isoformat()

    parametros = {
        "series_id": codigo,
        "api_key": config.FRED_API_KEY,
        "file_type": "json",
        "observation_start": desde,
        "observation_end": hasta
    }

    contenido = pedir_json(
        URL_FRED,
        parametros
    )

    observaciones = contenido.get(
        "observations", []
    )

    if not observaciones:
        raise ValueError(
            f"FRED no devolvió datos para {codigo}"
        )

    df = pd.DataFrame(observaciones)

    # Convertir fechas
    df["fecha"] = pd.to_datetime(
        df["date"],
        errors="coerce"
    )

    # Convertir valores
    df["valor"] = pd.to_numeric(
        df["value"],
        errors="coerce"
    )

    # Eliminar datos faltantes
    df = df.dropna(
        subset=["fecha", "valor"]
    )

    # Ordenar y quitar duplicados
    df = df.sort_values("fecha")

    df = df.drop_duplicates(
        subset=["fecha"],
        keep="last"
    )

    if df.empty:
        raise ValueError(
            f"No quedaron datos válidos para {codigo}"
        )

    return df[["fecha", "valor"]].reset_index(
        drop=True
    )


# ==========================================
# 6. MODO DEMO (SOLO PRUEBAS)
# ==========================================

def generar_serie_demo(
    codigo: str,
    frecuencia: str,
    semilla: int,
    hasta: str | None = None
) -> pd.DataFrame:
    """
    Genera observaciones sintéticas para pruebas.

    IMPORTANTE:
    No utilizar estos datos para el análisis
    económico ni para la entrega del Hito 2.
    """

    fin = hasta or date.today().isoformat()

    rng = np.random.default_rng(semilla)

    if frecuencia == "D":
        fechas = pd.date_range(
            "2014-01-01",
            fin,
            freq="B"
        )
    else:
        fechas = pd.date_range(
            "2010-01-01",
            fin,
            freq="MS"
        )

    n = len(fechas)
    t = np.arange(n)

    tendencia = 100 + 0.05 * t

    estacionalidad = 3 * np.sin(
        2 * np.pi * t
        / (252 if frecuencia == "D" else 12)
    )

    ruido = (
        rng.normal(0, 1.5, n).cumsum()
        * 0.3
    )

    valores = (
        tendencia
        + estacionalidad
        + ruido
    )

    return pd.DataFrame({
        "fecha": fechas,
        "valor": np.round(valores, 3)
    })


# ==========================================
# 7. EXTRACCIÓN DE TODAS LAS VARIABLES
# ==========================================

def extraer_todo(
    demo: bool = False,
    desde: str = "2010-01-01",
    hasta: str | None = None
) -> dict[str, pd.DataFrame]:
    """
    Descarga automáticamente todas las series
    definidas en config.py.

    Si una serie falla, continúa con las demás.

    Devuelve:
        Diccionario {codigo: DataFrame}.
    """

    resultados = {}
    fallidas = []

    catalogo = (
        [("BCCH", serie) for serie in config.SERIES_BCCH]
        + [("FRED", serie) for serie in config.SERIES_FRED]
    )

    print("\n====================================")
    print("EXTRACCIÓN DE DATOS ECONÓMICOS")
    print("====================================")

    print("Total de series:", len(catalogo))

    for i, (fuente, serie) in enumerate(catalogo):

        codigo, nombre, frecuencia, unidad, tema = serie

        print(f"\nDescargando: {nombre}")
        print("Fuente:", fuente)
        print("Código:", codigo)

        try:

            if demo:

                df = generar_serie_demo(
                    codigo,
                    frecuencia,
                    semilla=i,
                    hasta=hasta
                )

            elif fuente == "BCCH":

                df = extraer_serie_bcch(
                    codigo,
                    desde=desde,
                    hasta=hasta
                )

            else:

                df = extraer_serie_fred(
                    codigo,
                    desde=desde,
                    hasta=hasta
                )

            resultados[codigo] = df

            print("[OK] Descarga exitosa")
            print("Observaciones:", len(df))
            print("Primera fecha:", df["fecha"].min().date())
            print("Última fecha:", df["fecha"].max().date())

        except Exception as error:

            fallidas.append(nombre)

            print(
                "[ERROR]",
                enmascarar(str(error))
            )

    # ==========================================
    # 8. RESUMEN FINAL
    # ==========================================

    print("\n====================================")
    print("RESUMEN DE EXTRACCIÓN")
    print("====================================")

    print("Series configuradas:", len(catalogo))
    print("Series descargadas:", len(resultados))
    print("Series fallidas:", len(fallidas))

    if fallidas:
        print("\nVariables pendientes:")

        for nombre in fallidas:
            print("-", nombre)

    return resultados


# ==========================================
# 9. EJECUCIÓN DEL PROGRAMA
# ==========================================

if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="Extracción de datos económicos"
    )

    parser.add_argument(
        "--demo",
        action="store_true",
        help="Usar datos sintéticos de prueba"
    )

    parser.add_argument(
        "--desde",
        default="2010-01-01",
        help="Fecha inicial AAAA-MM-DD"
    )

    parser.add_argument(
        "--hasta",
        default=None,
        help="Fecha final AAAA-MM-DD"
    )

    args = parser.parse_args()

    if args.demo:
        print("ATENCIÓN: MODO DEMO - DATOS FICTICIOS")
    else:
        print("MODO: APIs OFICIALES")

    resultados = extraer_todo(
        demo=args.demo,
        desde=args.desde,
        hasta=args.hasta
    )

    if not resultados:
        sys.exit(
            "No se logró descargar ninguna serie."
        )

    print(
        f"\nProceso terminado: "
        f"{len(resultados)} series disponibles."
    )
