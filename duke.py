import streamlit as st

st.set_page_config(
    page_title="El Duke",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Encabezado discreto en esquina superior izquierda + limpieza visual
st.markdown(
    """
    <style>
        .block-container {
            padding-top: 1.2rem;
        }
        .duke-corner-title {
            position: fixed;
            top: 0.55rem;
            left: 1rem;
            z-index: 999;
            font-size: 0.78rem;
            font-weight: 600;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            color: #94a3b8;
            background: rgba(15, 23, 42, 0.85);
            border: 1px solid rgba(148, 163, 184, 0.25);
            padding: 0.22rem 0.55rem;
            border-radius: 6px;
        }
        [data-testid="stSidebar"] .stRadio > label {
            display: none;
        }
    </style>
    <div class="duke-corner-title">El Duke</div>
    """,
    unsafe_allow_html=True,
)

SECCIONES = [
    ("TERMINAL", "🖥️"),
    ("REDES SOCIALES", "🌐"),
    ("GEOLOCALIZACIÓN", "📍"),
    ("CORREOS", "✉️"),
    ("BLOQUEO LÍNEA + EQUIPO", "🔒"),
    ("TUMBA REDES", "🛑"),
    ("TUMBA BILLETERA", "💼"),
    ("CLONACIÓN WHATSAPP", "💬"),
    ("CLONACIÓN CELULAR", "📱"),
    ("HISTORIAL DE LLAMADAS", "📞"),
]

with st.sidebar:
    st.markdown(
        "<div style='font-size:0.75rem;color:#94a3b8;letter-spacing:0.08em;margin-bottom:0.4rem;'>EL DUKE · MÓDULOS</div>",
        unsafe_allow_html=True,
    )
    seleccion = st.radio(
        "Navegación",
        options=[nombre for nombre, _ in SECCIONES],
        format_func=lambda nombre: f"{dict(SECCIONES)[nombre]}  {nombre}",
        label_visibility="collapsed",
    )

icono_activo = dict(SECCIONES)[seleccion]
st.markdown(f"### {icono_activo} {seleccion}")
st.caption("Vista previa de interfaz (maqueta sin ejecución real sobre cuentas o dispositivos externos).")

if seleccion == "TERMINAL":
    st.code("duke@panel:~$ estado --modo demo\n[OK] Interfaz cargada correctamente.", language="bash")
    st.text_input("Comando de prueba (simulado)", placeholder="Ej. help, status, clear")
elif seleccion == "CLONACIÓN WHATSAPP":
    st.info("Módulo visual con distintivo de mensajería para pruebas de diseño y UX.")
    st.text_input("Referencia de sesión (demo)", placeholder="Solo formato de ejemplo")
elif seleccion == "GEOLOCALIZACIÓN":
    st.map({"lat": [-11.1067], "lon": [-77.6050]})
else:
    st.write(f"Contenido base preparado para el apartado **{seleccion}**.")
    st.button("Probar vista", key=seleccion)
