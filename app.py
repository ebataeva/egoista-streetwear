import streamlit as st

st.set_page_config(
    page_title="Egoista — Streetwear",
    page_icon=":material/diamond:",
    layout="wide",
)

# ── Hero ──────────────────────────────────────────

with st.container(horizontal_alignment="center"):
    st.space("large")
    st.markdown("## EGOISTA")
    st.caption("Barcelona · Madrid · EU")

st.space("medium")

with st.container(horizontal_alignment="center"):
    st.markdown(
        "### VÍSTETE PARA TI."
    )
    st.caption("Уличная элегантность для женщин, которые знают себе цену.")

st.space("large")

# ── Product grid ──────────────────────────────────

st.markdown("#### Первая коллекция")

col1, col2, col3, col4 = st.columns(4)

products = [
    ("Платье оверсайз", "Свободный крой, капюшон, хлопок 320 г/м²", "€79"),
    ("Платье-миди", "Облегающий силуэт, контрастная строчка", "€69"),
    ("Пиджак оверсайз", "Широкие плечи, стрит-детали", "€89"),
    ("Crop-пиджак", "Укороченный крой, молния, металл", "€75"),
]

for col, (name, desc, price) in zip([col1, col2, col3, col4], products):
    with col.container(border=True, height=320):
        st.space("small")
        with st.container(horizontal_alignment="center"):
            st.markdown(":material/diamond: :material/diamond: :material/diamond:")
        st.space("small")
        st.markdown(f"**{name}**")
        st.caption(desc)
        st.space("small")
        st.markdown(f":gold[{price}]")

st.space("large")

# ── About brand ───────────────────────────────────

st.markdown("#### О бренде")
col_a, col_b = st.columns(2)

with col_a:
    st.markdown("""
    **Egoista** — это не эгоизм. Это выбор себя.
    
    Стритвир для женщин от 15 до 50, которые 
    не боятся быть заметными. Платья и пиджаки, 
    созданные в Испании для европейского рынка.
    """)

with col_b:
    st.markdown("""
    :material/check: Локальное производство в EU  
    :material/check: Премиальные ткани  
    :material/check: Ограниченные дропы  
    :material/check: Доставка по всей Европе  
    """)

st.space("large")

# ── CTA ───────────────────────────────────────────

with st.container(horizontal_alignment="center", border=True):
    st.space("medium")
    st.markdown("#### Скоро запуск")
    st.markdown("Подпишись, чтобы узнать первой о старте продаж.")
    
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
                "Подписаться",
                type="primary",
                icon=":material/send:",
                width="stretch",
            )
        if submitted and email:
            st.toast("Спасибо! Мы напишем тебе первой :material/heart:", icon=":material/check:")

    st.space("medium")

st.space("large")

# ── Footer ────────────────────────────────────────

with st.container(horizontal_alignment="center"):
    st.caption("Egoista © 2026 · Barcelona · :material/diamond:")
