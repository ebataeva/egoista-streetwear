import streamlit as st

st.markdown("## Hablemos")

st.space("medium")

col_a, col_b = st.columns([1, 1], vertical_alignment="center")

with col_a:
    st.markdown("### Escríbenos")
    st.markdown("¿Prensa? ¿Colaboración? ¿Pedido especial?")
    st.markdown("Estamos aquí.")

    with st.form("contact", border=False):
        nombre = st.text_input("Nombre", placeholder="María García")
        email = st.text_input("Email", placeholder="maria@email.com")
        mensaje = st.text_area("Mensaje", placeholder="Cuéntanos...", height=120)
        enviado = st.form_submit_button(
            "Enviar",
            type="primary",
            icon=":material/send:",
        )
        if enviado and nombre and email:
            st.toast(
                "¡Mensaje enviado! Te respondemos en 24h :material/schedule:",
                icon=":material/check_circle:",
            )

with col_b:
    st.image(
        "https://images.unsplash.com/photo-1445205170230-053b83016050?w=600&h=700&fit=crop",
        use_container_width=True,
    )

st.space("large")

# ── Info ──────────────────────────────────────────

st.markdown("### Nuestro estudio")

col1, col2, col3 = st.columns(3)

with col1:
    with st.container(border=True, height=180):
        st.markdown("#### :material/location_on: Dirección")
        st.markdown("Carrer de Joaquín Costa, 42")
        st.markdown("08001 Barcelona, España")

with col2:
    with st.container(border=True, height=180):
        st.markdown("#### :material/mail: Email")
        st.markdown("hola@egoista.es")
        st.markdown("prensa@egoista.es")

with col3:
    with st.container(border=True, height=180):
        st.markdown("#### :material/schedule: Horario")
        st.markdown("Lun–Vie: 10:00–18:00")
        st.markdown("Sáb: 11:00–14:00")
        st.markdown("Dom: cerrado")

st.space("large")

# ── Redes ─────────────────────────────────────────

with st.container(horizontal_alignment="center"):
    st.markdown("### Síguenos")
    cols = st.columns(4)
    with cols[0]:
        st.markdown("#### :material/camera: Instagram")
        st.caption("@egoista.street")
    with cols[1]:
        st.markdown("#### :material/play_circle: TikTok")
        st.caption("@egoista.street")
    with cols[2]:
        st.markdown("#### :material/thumb_up: Facebook")
        st.caption("/egoistastreet")
    with cols[3]:
        st.markdown("#### :material/image: Pinterest")
        st.caption("/egoistastreet")

st.space("large")

with st.container(horizontal_alignment="center"):
    st.caption("Egoista © 2026 · Barcelona · :material/diamond:")
