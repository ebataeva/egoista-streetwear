import streamlit as st

# ── Hero ──────────────────────────────────────────

col_img, col_text = st.columns([1, 1], vertical_alignment="center")

with col_img:
    st.image(
        "https://images.unsplash.com/photo-1441984904996-e0b6ba687e04?w=600&h=700&fit=crop",
        use_container_width=True,
    )

with col_text:
    st.markdown("## Esto no es moda.")
    st.markdown("### Es actitud.")

st.space("large")

# ── Manifiesto ────────────────────────────────────

st.markdown("### El manifiesto")

col_a, col_b, col_c = st.columns(3)

with col_a:
    with st.container(border=True, height=220):
        st.markdown("#### 01")
        st.markdown("No vestimos cuerpos. Vestimos personalidades.")

with col_b:
    with st.container(border=True, height=220):
        st.markdown("#### 02")
        st.markdown("Cada puntada es una declaración de intenciones.")

with col_c:
    with st.container(border=True, height=220):
        st.markdown("#### 03")
        st.markdown("La elegancia no pide permiso. Se pone y punto.")

st.space("large")

# ── Imagen ────────────────────────────────────────

st.image(
    "https://images.unsplash.com/photo-1520006403909-838d6b92c22e?w=1200&h=400&fit=crop",
    use_container_width=True,
)

st.space("large")

# ── Origen ────────────────────────────────────────

st.markdown("### De Barcelona al mundo")

col_a, col_b = st.columns([1, 1], vertical_alignment="center")

with col_a:
    st.markdown("""
    Egoista nació en el Raval, entre grafitis y talleres de costura.
    
    Somos dos —una diseñadora y su mejor amiga programadora—
    que un día se cansaron de no encontrar ropa que hablara su idioma.
    
    Así que decidimos crearla.
    
    **Hecho en España.** Diseñado para todas.
    """)

with col_b:
    st.image(
        "https://images.unsplash.com/photo-1524504388940-b1c1722653e1?w=600&h=400&fit=crop",
        use_container_width=True,
    )

st.space("large")

# ── Broma ─────────────────────────────────────────

with st.container(horizontal_alignment="center"):
    st.markdown("---")
    st.markdown("###### 🤫 Chiste interno del equipo")
    st.markdown("""
    > — ¿Cuántos diseñadores hacen falta para cambiar una bombilla?  
    > — Ninguno. No es una bombilla, es una *experiencia lumínica* en negro. 🖤
    """)
    st.caption("(Si te ha dado risa, eres de los nuestros.)")

st.space("large")

with st.container(border=True, horizontal_alignment="center"):
    st.space("small")
    st.markdown("#### Egoista no es egoísmo.")
    st.markdown("Es elegirte a ti primero, sin pedir disculpas.")
    st.space("small")
