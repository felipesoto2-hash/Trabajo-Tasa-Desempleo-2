"""
Configuración central del proyecto.

Las credenciales se leen desde el archivo .env (NUNCA subir credenciales a GitHub).
Copien .env.example a .env y completen sus claves.
"""
import os
from pathlib import Path

from dotenv import load_dotenv

# Rutas del proyecto
RAIZ = Path(__file__).resolve().parents[1]
RUTA_DATOS = RAIZ / "data"
RUTA_DB = RUTA_DATOS / "coyuntura.db"
RUTA_SQL = RAIZ / "sql"

# Cargar credenciales desde .env
load_dotenv(RAIZ / ".env")

# --- Banco Central de Chile ---
# Registro gratuito en: https://si3.bcentral.cl/Siete/es/Siete/API
BCCH_USUARIO = os.getenv("BCCH_USUARIO", "")
BCCH_PASSWORD = os.getenv("BCCH_PASSWORD", "")
BCCH_TOKEN = os.getenv("BCCH_TOKEN", "")

# --- FRED (Reserva Federal de St. Louis) ---
# API key gratuita en: https://fred.stlouisfed.org/docs/api/api_key.html
FRED_API_KEY = os.getenv("FRED_API_KEY", "")

# ============================================================
# CATÁLOGO DE SERIES DEL PROYECTO
# Cada equipo debe editar este catálogo con sus propias series.
# Los códigos del BCCh se buscan en https://si3.bcentral.cl/siete
# (el código aparece en la ficha de cada serie).
# ============================================================
SERIES_BCCH = [
    # (codigo, nombre, frecuencia, unidad, id_tema)
    # --- MERCADO LABORAL (Variable Objetivo y Componentes ENE-INE) ---
    ("F049.DES.TAS.INE9.10.M", "Tasa de desocupación nacional", "M", "%", 3),
    ("F049.DES.TAS.INE.D02.M", "Tasa de desocupación hombres", "M", "%", 3),
    ("F049.DES.TAS.INE.D03.M", "Tasa de desocupación mujeres", "M", "%", 3),
    ("F049.OCU.PMT.INE9.10.M", "Ocupados totales", "M", "Miles de personas", 3),
    ("F049.FT.PMT.INE9.10.M", "Fuerza de trabajo total", "M", "Miles de personas", 3),

    # --- ACTIVIDAD ECONÓMICA (Ley de Okun) ---
    ("F032.IMC.IND.Z.Z.EP18.Z.Z.0.M", "Imacec (índice)", "M", "índice 2018=100", 1),
    ("F032.IMC.IND.Z.Z.EP18.N03.Z.0.M", "Imacec no minero (índice)", "M", "índice 2018=100", 1),
    
    # --- PRECIOS Y COSTOS ---
    ("F074.IPC.VAR.Z.Z.C.M", "IPC, variación mensual", "M", "var. % mensual", 2),
    
   # --- POLÍTICA MONETARIA Y SECTOR EXTERNO ---

    ("F022.TPM.TIN.D001.NO.Z.D", "Tasa de Política Monetaria (TPM)", "D", "% anual", 4),

    ("F073.TCO.PRE.Z.D", "Tipo de cambio observado (CLP/USD)", "D", "CLP/USD", 5),

    ("F019.PPB.PRE.40.M", "Precio del cobre refinado BML", "M", "USD/libra", 5),

    ("F019.PPB.PRE.41AB.M", "Precio del petróleo Brent", "M", "USD/barril", 5),
]

SERIES_FRED = [
    # (codigo, nombre, frecuencia, unidad, id_tema)
    ("FEDFUNDS", "Tasa Fed Funds (EE.UU.)", "M", "% anual", 6),
    ("CPIAUCSL", "IPC Estados Unidos (índice)", "M", "índice", 6),
    ("UNRATE", "Tasa de desempleo EE.UU.", "M", "%", 6),
] 
