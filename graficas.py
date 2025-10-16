# file: habitos_saludables.py
# Ejecuta con: streamlit run habitos_saludables.py

import streamlit as st
from math import isfinite

# ========== CONFIGURACIÓN (EDITA ESTAS VARIABLES ANTES DE CORRER) ==========
# Metas (unidades sugeridas)
META_AGUA_L_DIA = 2.0        # litros por día
META_SUENO_H_DIA = 8.0       # horas por noche
META_ACT_MIN_SEM = 150       # minutos por semana (OMS)

# Progreso actual (simulado)
AGUA_ACTUAL_L = 1.2          # litros consumidos hoy
SUENO_ACTUAL_H = 6.5         # horas dormidas última noche
ACT_ACTUAL_MIN = 90          # minutos acumulados en la semana

# Opcional: nombres/identificadores del usuario o del período (para mostrar)
USUARIO = "Juan"
DIA_TEXTO = "Hoy"
SEMANA_TEXTO = "Esta semana"
# ==========================================================================

st.set_page_config(page_title="Hábitos saludables", page_icon="💧", layout="centered")

# ---- helpers ----
def pct(actual, meta):
    if meta is None or meta <= 0:
        return 0
    p = (actual / meta) * 100
    # Limitar al rango 0..100 para la barra
    return max(0, min(100, int(round(p))))

def estado_texto(actual, meta, unidad):
    if meta <= 0:
        return "Meta no definida"
    diff = meta - actual
    if diff > 0:
        return f"Te faltan {diff:.1f} {unidad}"
    elif diff < 0:
        return f"¡Superaste la meta por {abs(diff):.1f} {unidad}!"
    else:
        return "Meta exacta alcanzada"

def chip(texto):
    st.markdown(
        f"""
        <span style="
            background:#F1F5F9;
            color:#0F172A;
            padding:4px 10px;
            border-radius:999px;
            font-size:12px;
            border:1px solid #E2E8F0;
        ">{texto}</span>
        """,
        unsafe_allow_html=True
    )

def card_inicio(titulo, emoji):
    st.markdown(
        f"""
        <div style="
            background:linear-gradient(180deg,#ffffff, #fafafa);
            border:1px solid #eaeaea;
            border-radius:16px;
            padding:18px 18px 10px 18px;
            margin:0 0 10px 0;
            box-shadow:0 3px 12px rgba(0,0,0,.04);
        ">
            <div style="display:flex;justify-content:space-between;align-items:center;">
                <h3 style="margin:0;font-size:20px;">{emoji} {titulo}</h3>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

def barra_progreso(titulo, actual, meta, unidad, subtitulo):
    card_inicio(titulo, "📊")
    # Porcentaje para la barra
    porcentaje = pct(actual, meta)
    col1, col2 = st.columns([2,1])
    with col1:
        st.write(subtitulo)
    with col2:
        chip(f"{porcentaje}%")

    st.progress(porcentaje)

    colm1, colm2, colm3 = st.columns(3)
    with colm1:
        st.metric("Actual", f"{actual:.1f} {unidad}")
    with colm2:
        st.metric("Meta", f"{meta:.1f} {unidad}")
    with colm3:
        st.write(estado_texto(actual, meta, unidad))
    st.divider()

# ---- UI principal ----
st.title("Hábitos saludables")
st.caption("Vista de progreso — barras basadas en tus metas (valores simulados).")

st.markdown(f"**Usuario:** {USUARIO}")
st.write("Edita las variables al inicio del archivo para conectarlo luego con otras pantallas/datos reales.")

# Agua
barra_progreso(
    titulo="Hidratación",
    actual=AGUA_ACTUAL_L,
    meta=META_AGUA_L_DIA,
    unidad="L",
    subtitulo=f"Consumo de agua {DIA_TEXTO}"
)

# Sueño
barra_progreso(
    titulo="Tiempo de sueño",
    actual=SUENO_ACTUAL_H,
    meta=META_SUENO_H_DIA,
    unidad="h",
    subtitulo=f"Horas de sueño {DIA_TEXTO}"
)

# Actividad física
barra_progreso(
    titulo="Actividad física",
    actual=ACT_ACTUAL_MIN,
    meta=META_ACT_MIN_SEM,
    unidad="min",
    subtitulo=f"Minutos de actividad {SEMANA_TEXTO}"
)

# Nota para futuras integraciones
with st.expander("Cómo enlazar con otras pantallas (nota rápida)"):
    st.markdown(
        """
        - Mantén las variables `META_*` y `*_ACTUAL_*` como **estado global** o **Session State** si las actualizarás en otras pantallas.
        - Si usarás formularios en otra pestaña para que el usuario registre avances, guarda esos datos y **actualiza las variables** antes de renderizar esta página.
        - Para múltiples días/semanas, considera almacenar series temporales y calcular el acumulado del día/semana aquí.
        """
    )
