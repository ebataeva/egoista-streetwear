import streamlit as st

# ── Hero ──────────────────────────────────────────

col_img, col_text = st.columns([1, 1], vertical_alignment="center")

with col_img:
    st.image(
        "https://images.unsplash.com/photo-1485968579580-b6d095142e6e?w=600&h=800&fit=crop",
        use_container_width=True,
    )

with col_text:
    st.markdown("# EGOISTA")
    st.markdown("#### Vístete para ti.")
    st.caption("Streetwear de lujo para mujeres que escriben sus propias reglas.")
    st.caption("Barcelona · Madrid · Toda Europa")

st.space("large")

# ── Colección destacada ───────────────────────────

st.markdown("### Colección debut")

col1, col2, col3, col4 = st.columns(4)

products = [
    ("Vestido oversize", "Silueta libre, capucha integrada, algodón 320 g/m²", "€79",
     "https://images.unsplash.com/photo-1595777457583-95e059d581b8?w=400&h=500&fit=crop"),
    ("Vestido midi", "Corte ajustado, costura de contraste, tejido premium", "€69",
     "https://images.unsplash.com/photo-1572804013309-59a88b7e92f1?w=400&h=500&fit=crop"),
    ("Blazer oversize", "Hombros anchos, detalles urbanos, lana fría", "€89",
     "https://images.unsplash.com/photo-1591047139829-d91aecb6caea?w=400&h=500&fit=crop"),
    ("Blazer crop", "Corte corto, cremallera metálica, forro de satén", "€75",
     "https://images.unsplash.com/photo-1558618666-fcd25c85f82e?w=400&h=500&fit=crop"),
]

for col, (name, desc, price, img_url) in zip([col1, col2, col3, col4], products):
    with col.container(border=True, height=460):
        st.image(img_url, use_container_width=True)
        st.markdown(f"**{name}**")
        st.caption(desc)
        st.markdown(f":gold[{price}]")

st.space("large")

# ── Lookbook ──────────────────────────────────────

st.markdown("### Lookbook")

lb1, lb2, lb3 = st.columns(3)

with lb1:
    st.image(
        "https://images.unsplash.com/photo-1490481651871-ab68de25d43d?w=500&h=600&fit=crop",
        use_container_width=True,
    )
with lb2:
    st.image(
        "https://images.unsplash.com/photo-1469334031218-e382a71b716b?w=500&h=600&fit=crop",
        use_container_width=True,
    )
with lb3:
    st.image(
        "https://images.unsplash.com/photo-1509631179647-0177331693ae?w=500&h=600&fit=crop",
        use_container_width=True,
    )

st.space("large")

# ── Broma ─────────────────────────────────────────

with st.expander("🤫 Un secreto...", icon=":material/psychology:"):
    st.markdown("""
    > — ¿Por qué las chaquetas de Egoista nunca se pelean?  
    > — Porque siempre dan la talla. 😎
    
    ^(Lo siento, el diseñador insistió.)
    """)

st.space("large")

# ── CTA ───────────────────────────────────────────

with st.container(horizontal_alignment="center", border=True):
    st.space("medium")
    st.markdown("### ¿Lista para el lanzamiento?")
    st.markdown("Déjanos tu email y te avisamos antes que a nadie.")
    with st.form("subscribe", border=False):
        cols = st.columns([3, 1])
        with cols[0]:
            email = st.text_input(
                "Email",
                placeholder="tu@email.com",
                label_visibility="collapsed",
            )
        with cols[1]:
            submitted = st.form_submit_button(
                "Suscribirme",
                type="primary",
                icon=":material/send:",
                width="stretch",
            )
        if submitted and email:
            st.toast("¡Gracias! Serás la primera en saberlo :material/favorite:", icon=":material/check:")

    st.space("medium")

st.space("large")

with st.container(horizontal_alignment="center"):
    st.caption("Egoista © 2026 · Barcelona · :material/diamond:")
