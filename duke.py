import time
import streamlit as st

st.set_page_config(
    page_title="El Duke",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
        .block-container { padding-top: 1.2rem; }
        .duke-corner {
            position: fixed;
            top: 0.55rem;
            left: 1rem;
            z-index: 999;
            font-size: 0.76rem;
            font-weight: 600;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            color: #94a3b8;
            background: rgba(15, 23, 42, 0.88);
            border: 1px solid rgba(148, 163, 184, 0.25);
            padding: 0.2rem 0.55rem;
            border-radius: 6px;
        }
        [data-testid="stSidebar"] .stRadio > label { display: none; }
    </style>
    <div class="duke-corner">El Duke</div>
    """,
    unsafe_allow_html=True,
)

SECCIONES = [
    ("REGISTRO DE HOTELES", "🏨"),
    ("GEOLOCALIZACIÓN", "📍"),
    ("TUMBAR REDES", "🌐"),
    ("BLOQUEAR LÍNEA", "📵"),
    ("CLONACIÓN CELULAR", "📱"),
]

with st.sidebar:
    st.markdown(
        "<div style='font-size:0.75rem;color:#94a3b8;letter-spacing:0.08em;margin-bottom:0.4rem;'>EL DUKE · PANEL</div>",
        unsafe_allow_html=True,
    )
    modulo = st.radio(
        "Módulos",
        options=[nombre for nombre, _ in SECCIONES],
        format_func=lambda n: f"{dict(SECCIONES)[n]}  {n}",
        label_visibility="collapsed",
    )

icono = dict(SECCIONES)[modulo]
st.markdown(f"### {icono} {modulo}")
st.caption("Modo demostración UI/UX: datos y estados simulados, sin ejecución real sobre terceros.")

# 1. REGISTRO DE HOTELES
if modulo == "REGISTRO DE HOTELES":
    st.subheader("Documento")
    dni = st.text_input("Buscar por número de DNI", placeholder="Ej. 45891230")
    if st.button("Buscar DNI"):
        if dni.strip():
            st.success(f"Ficha de prueba cargada para DNI: {dni.strip()}")
            st.json(
                {
                    "documento": dni.strip(),
                    "estado_demo": "Registro ficticio",
                    "hotel": "Hospedaje Demo Central",
                    "habitacion": "204",
                }
            )
        else:
            st.warning("Ingresa un número de DNI para probar la búsqueda.")

# 2. GEOLOCALIZACIÓN
elif modulo == "GEOLOCALIZACIÓN":
    tab_archivo, tab_foto, tab_link = st.tabs(
        ["Crear en modo de archivo", "Foto con GPS", "Crear link con rastreo"]
    )
    with tab_archivo:
        nombre_arch = st.text_input("Nombre del archivo", value="registro_demo.txt")
        nota = st.text_area("Contenido de prueba", placeholder="Notas o coordenadas de ejemplo")
        if st.button("Generar archivo demo"):
            st.download_button(
                "Descargar archivo",
                data=f"Archivo: {nombre_arch}\nNota: {nota}\nModo: demo\n",
                file_name=nombre_arch or "registro_demo.txt",
            )
    with tab_foto:
        foto = st.file_uploader("Sube una foto de ejemplo", type=["jpg", "jpeg", "png"])
        if foto:
            st.image(foto, caption="Vista previa", use_container_width=True)
            st.info("Coordenadas GPS (simulación): -11.1067, -77.6050")
    with tab_link:
        etiqueta = st.text_input("Etiqueta del enlace", placeholder="Ej. prueba_entrega")
        if st.button("Crear link demo"):
            slug = (etiqueta.strip() or "demo").replace(" ", "-")
            st.code(f"https://ejemplo-demo.local/track/{slug}")

# 3. TUMBAR REDES
elif modulo == "TUMBAR REDES":
    red = st.selectbox("Plataforma", ["Facebook", "TikTok", "Instagram"])
    url_red = st.text_input("Pega el link de la red social", placeholder="https://...")
    if st.button("Analizar enlace"):
        if not url_red.strip():
            st.warning("Coloca un enlace primero.")
        else:
            etiqueta_red = {"Facebook": "FB", "TikTok": "TikTok", "Instagram": "Instagram"}[red]
            with st.spinner(f"Cargando {etiqueta_red}..."):
                time.sleep(1.2)
            st.info(f"Simulación completada para {etiqueta_red}: enlace recibido ({url_red.strip()}).")

# 4. BLOQUEAR LÍNEA
elif modulo == "BLOQUEAR LÍNEA":
    numero = st.text_input("Buscar número de celular", placeholder="Ej. 987654321")
    if st.button("Consultar IMEI"):
        if not numero.strip():
            st.warning("Ingresa un número de celular.")
        else:
            imei_demo = "356938035643809"
            st.session_state["imei_demo"] = imei_demo
            st.write(f"**Número consultado:** {numero.strip()}")
            st.code(f"IMEI registrado (demo): {imei_demo}")
    if st.session_state.get("imei_demo"):
        if st.button("Simular reporte por IMEI"):
            st.success(f"Flujo simulado enviado para IMEI {st.session_state['imei_demo']}.")

# 5. CLONACIÓN CELULAR
elif modulo == "CLONACIÓN CELULAR":
    tel = st.text_input("Número de teléfono de la persona", placeholder="Ej. 912345678")
    if st.button("Iniciar vista previa"):
        if not tel.strip():
            st.warning("Ingresa un número de teléfono.")
        else:
            progreso = st.progress(0)
            estado = st.empty()
            for pct in (25, 60, 100):
                estado.text(f"Simulando interfaz para {tel.strip()}... {pct}%")
                progreso.progress(pct)
                time.sleep(0.4)
            st.info("Vista previa terminada (sin acceso real al dispositivo).")
