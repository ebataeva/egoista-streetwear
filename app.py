import streamlit as st

st.set_page_config(
    page_title="Egoista — Streetwear",
    page_icon=":material/diamond:",
    layout="wide",
)

pages = {
    "🏠": [
        st.Page("app_pages/inicio.py", title="Inicio", icon=":material/home:"),
    ],
    "Colección": [
        st.Page("app_pages/coleccion.py", title="Colección", icon=":material/checkroom:"),
    ],
    "Mundo": [
        st.Page("app_pages/historia.py", title="Nuestra historia", icon=":material/auto_stories:"),
        st.Page("app_pages/contacto.py", title="Contacto", icon=":material/mail:"),
    ],
}

pg = st.navigation(pages)
pg.run()
