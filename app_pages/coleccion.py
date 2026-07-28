import streamlit as st

st.markdown("## La colección")

st.markdown("Cuatro piezas. Infinitas combinaciones. Un manifiesto.")

st.space("medium")

# ── Product 1 ─────────────────────────────────────

col_a, col_b = st.columns([1, 1], vertical_alignment="center")

with col_a:
    st.image(
        "https://images.unsplash.com/photo-1595777457583-95e059d581b8?w=600&h=700&fit=crop",
        use_container_width=True,
    )

with col_b:
    st.markdown("### 01 — Vestido oversize")
    st.markdown(":gold[**€79**]")
    st.markdown("""
    La pieza que define Egoista. Capucha integrada, bolsillo canguro,
    algodón pesado de 320 g/m². Tan cómodo que dormirás con él.
    """)
    st.caption("Colores: Negro · Gris piedra · Vino")
    st.caption("Tallas: XS–XXL")

st.space("large")

# ── Product 2 ─────────────────────────────────────

col_a, col_b = st.columns([1, 1], vertical_alignment="center")

with col_b:
    st.markdown("### 02 — Vestido midi")
    st.markdown(":gold[**€69**]")
    st.markdown("""
    La silueta que enamora. Costuras de contraste, escote redondo,
    tejido con elastano para movimiento total. Del día a la noche.
    """)
    st.caption("Colores: Negro · Beige · Verde botella")
    st.caption("Tallas: XS–XXL")

with col_a:
    st.image(
        "https://images.unsplash.com/photo-1572804013309-59a88b7e92f1?w=600&h=700&fit=crop",
        use_container_width=True,
    )

st.space("large")

# ── Product 3 ─────────────────────────────────────

col_a, col_b = st.columns([1, 1], vertical_alignment="center")

with col_a:
    st.image(
        "https://images.unsplash.com/photo-1591047139829-d91aecb6caea?w=600&h=700&fit=crop",
        use_container_width=True,
    )

with col_b:
    st.markdown("### 03 — Blazer oversize")
    st.markdown(":gold[**€89**]")
    st.markdown("""
    Poder en estado puro. Hombros marcados, botonadura dorada,
    lana fría italiana. La chaqueta que te hará cerrar tratos.
    """)
    st.caption("Colores: Negro · Crema · Azul marino")
    st.caption("Tallas: XS–XXL")

st.space("large")

# ── Product 4 ─────────────────────────────────────

col_a, col_b = st.columns([1, 1], vertical_alignment="center")

with col_b:
    st.markdown("### 04 — Blazer crop")
    st.markdown(":gold[**€75**]")
    st.markdown("""
    Rebeldía con clase. Cremallera frontal dorada, forro de satén,
    largo a la cintura. Perfecto con vaqueros o sobre un vestido.
    """)
    st.caption("Colores: Negro · Rojo · Plata")
    st.caption("Tallas: XS–XXL")

with col_a:
    st.image(
        "https://images.unsplash.com/photo-1558618666-fcd25c85f82e?w=600&h=700&fit=crop",
        use_container_width=True,
    )

st.space("large")

# ── Tabla de tallas ───────────────────────────────

with st.expander("📏 Guía de tallas", icon=":material/straighten:"):
    st.markdown("""
    | Talla | Pecho (cm) | Cintura (cm) | Cadera (cm) |
    |-------|------------|--------------|--------------|
    | XS    | 80–84      | 62–66        | 88–92        |
    | S     | 85–89      | 67–71        | 93–97        |
    | M     | 90–94      | 72–76        | 98–102       |
    | L     | 95–99      | 77–81        | 103–107      |
    | XL    | 100–105    | 82–87        | 108–113      |
    | XXL   | 106–112    | 88–94        | 114–120      |
    """)

st.space("medium")

with st.container(horizontal_alignment="center"):
    st.caption("Cada prenda se confecciona bajo pedido. Tiempo de entrega: 7–14 días.")
