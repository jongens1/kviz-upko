import streamlit as st
import pandas as pd

# 1. NASTAVENIE STRÁNKY
st.set_page_config(
    page_title="Vedomostný Kvíz",
    page_icon="🧠",
    layout="wide"
)

# Vlastné CSS pre väčšie písmo vhodné na projektor / prezentáciu
st.markdown("""
    <style>
    .big-question {
        font-size: 36px !important;
        font-weight: 700;
        padding: 30px;
        background-color: #1E293B;
        color: #F8FAFC;
        border-radius: 15px;
        border-left: 8px solid #3B82F6;
        margin: 20px 0;
    }
    .answer-box {
        font-size: 28px !important;
        font-weight: 600;
        padding: 20px;
        background-color: #064E3B;
        color: #ECFDF5;
        border-radius: 12px;
        border-left: 8px solid #10B981;
        margin-top: 15px;
    }
    .topic-badge {
        font-size: 20px;
        color: #93C5FD;
        font-weight: bold;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    </style>
""", unsafe_allow_html=True)

# 2. DÁTA KVÍZU (5 kôl, 2 témy v každom kole, ukážkových 10 otázok na kolo)
# Tu si neskôr jednoducho prepíšeš vlastné témy, otázky a odpovede.
def vytvor_vzorovy_kviz():
    kviz = {}
    temy_kol = {
        1: ("Geografia", "História"),
        2: ("Film a seriály", "Hudba"),
        3: ("Veda a technika", "Príroda"),
        4: ("Šport", "Gastronómia"),
        5: ("Slovensko", "Mix a zaujímavosti")
    }
    
    for kolo, (tema1, tema2) in temy_kol.items():
        otazky = []
        # 5 otázok pre Tému 1 (alebo 6 ak chceš 12 na kolo)
        for i in range(1, 6):
            otazky.append({
                "tema": tema1,
                "otazka": f"Kolo {kolo} ({tema1}) – Ukážková otázka č. {i}: Ktoré mesto je hlavným mestom...?",
                "odpoved": f"Správna odpoveď na otázku {i} ({tema1})"
            })
        # 5 otázok pre Tému 2 (alebo 6 ak chceš 12 na kolo)
        for i in range(6, 11):
            otazky.append({
                "tema": tema2,
                "otazka": f"Kolo {kolo} ({tema2}) – Ukážková otázka č. {i}: V ktorom roku sa odohrala udalosť...?",
                "odpoved": f"Správna odpoveď na otázku {i} ({tema2})"
            })
        kviz[f"Kolo {kolo}"] = otazky
    return kviz

KVIZ_DATA = vytvor_vzorovy_kviz()

# 3. INICIALIZÁCIA STAVU APLIKÁCIE (pamäť počas klikania)
if "aktualne_kolo" not in st.session_state:
    st.session_state.aktualne_kolo = "Kolo 1"
if "index_otazky" not in st.session_state:
    st.session_state.index_otazky = 0
if "ukaz_odpoved" not in st.session_state:
    st.session_state.ukaz_odpoved = False
if "timy" not in st.session_state:
    # Predvolené tímy a ich body po kolách
    st.session_state.timy = pd.DataFrame({
        "Tím": ["Tím Alfa", "Tím Beta", "Tím Gama", "Tím Delta"],
        "Kolo 1": [0.0, 0.0, 0.0, 0.0],
        "Kolo 2": [0.0, 0.0, 0.0, 0.0],
        "Kolo 3": [0.0, 0.0, 0.0, 0.0],
        "Kolo 4": [0.0, 0.0, 0.0, 0.0],
        "Kolo 5": [0.0, 0.0, 0.0, 0.0],
    })

# 4. BOČNÝ PANEL (OVLÁDANIE MODERÁTORA)
with st.sidebar:
    st.header("🎛️ Ovládanie kvízu")
    rezim = st.radio(
        "Vyber obrazovku:",
        ["📽️ Prezentácia (Otázky)", "✅ Vyhodnotenie odpovedí", "🏆 Výsledky tímov"]
    )
    
    st.divider()
    
    vybrane_kolo = st.selectbox("Vyber kolo:", list(KVIZ_DATA.keys()))
    if vybrane_kolo != st.session_state.aktualne_kolo:
        st.session_state.aktualne_kolo = vybrane_kolo
        st.session_state.index_otazky = 0
        st.session_state.ukaz_odpoved = False
        st.rerun()

# ==========================================
# REŽIM 1: PREZENTÁCIA OTÁZOK
# ==========================================
if rezim == "📽️ Prezentácia (Otázky)":
    otazky_kola = KVIZ_DATA[st.session_state.aktualne_kolo]
    celkom_otazok = len(otazky_kola)
    idx = st.session_state.index_otazky
    aktualna = otazky_kola[idx]

    # Horná lišta s informáciami
    col_info1, col_info2 = st.columns([3, 1])
    with col_info1:
        st.markdown(f"<div class='topic-badge'>{st.session_state.aktualne_kolo} • Téma: {aktualna['tema']}</div>", unsafe_allow_html=True)
    with col_info2:
        st.markdown(f"<h3 style='text-align: right;'>Otázka {idx + 1} / {celkom_otazok}</h3>", unsafe_allow_html=True)

    # Progress bar kola
    st.progress((idx + 1) / celkom_otazok)

    # Samotná otázka
    st.markdown(f"<div class='big-question'>{aktualna['otazka']}</div>", unsafe_allow_html=True)

    # Odpoveď (zobrazí sa len po kliknutí na tlačidlo)
    if st.session_state.ukaz_odpoved:
        st.markdown(f"<div class='answer-box'>💡 Odpoveď: {aktualna['odpoved']}</div>", unsafe_allow_html=True)

    st.write("")
    # Navigačné tlačidlá
    c1, c2, c3, c4 = st.columns([1, 1, 2, 1])
    
    with c1:
        if st.button("⬅️ Predchádzajúca", use_container_width=True, disabled=(idx == 0)):
            st.session_state.index_otazky -= 1
            st.session_state.ukaz_odpoved = False
            st.rerun()

    with c2:
        if st.button("Ďalšia ➡️", use_container_width=True, disabled=(idx == celkom_otazok - 1)):
            st.session_state.index_otazky += 1
            st.session_state.ukaz_odpoved = False
            st.rerun()

    with c3:
        tlacidlo_text = "🙈 Skryť odpoveď" if st.session_state.ukaz_odpoved else "👁️ Ukázať správnu odpoveď"
        if st.button(tlacidlo_text, use_container_width=True):
            st.session_state.ukaz_odpoved = not st.session_state.ukaz_odpoved
            st.rerun()

# ==========================================
# REŽIM 2: RÝCHLY PREHĽAD ODPOVEDÍ KOLA
# ==========================================
elif rezim == "✅ Vyhodnotenie odpovedí":
    st.title(f"✅ Správne odpovede – {st.session_state.aktualne_kolo}")
    otazky_kola = KVIZ_DATA[st.session_state.aktualne_kolo]
    
    for i, polozka in enumerate(otazky_kola, start=1):
        with st.expander(f"{i}. [{polozka['tema']}] {polozka['otazka']}", expanded=True):
            st.success(f"**Odpoveď:** {polozka['odpoved']}")

# ==========================================
# REŽIM 3: TABUĽKA VÝSLEDKOV TÍMOV
# ==========================================
elif rezim == "🏆 Výsledky tímov":
    st.title("🏆 Priebežné poradie a výsledky kôl")
    
    col_tab1, col_tab2 = st.columns([3, 2])
    
    with col_tab1:
        st.subheader("Zadávanie bodov (klikni do bunky a prepíš)")
        # Editovateľná tabuľka - môžeš pridávať aj nové riadky (tímy)
        upravena_tabulka = st.data_editor(
            st.session_state.timy,
            num_rows="dynamic",
            use_container_width=True,
            key="editor_bodov"
        )
        st.session_state.timy = upravena_tabulka

    with col_tab2:
        st.subheader("Aktuálne poradie")
        vysledky = st.session_state.timy.copy()
        kola_stlpce = ["Kolo 1", "Kolo 2", "Kolo 3", "Kolo 4", "Kolo 5"]
        vysledky["SPOLU"] = vysledky[kola_stlpce].sum(axis=1)
        vysledky = vysledky.sort_values(by="SPOLU", ascending=False).reset_index(drop=True)
        vysledky.index += 1  # Poradie od 1. miesta
        
        st.dataframe(
            vysledky[["Tím", "SPOLU"]],
            use_container_width=True
        )
