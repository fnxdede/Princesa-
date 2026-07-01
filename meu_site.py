import streamlit as st

def check_password():
    if "authenticated" not in st.session_state:
        st.session_state.authenticated = False

    if st.session_state.authenticated:
        return True

    st.title("🔒 Acesso Restrito")

    password = st.text_input("Digite a senha:", type="password")

    if st.button("Entrar"):
        if password == st.secrets["APP_PASSWORD"]:
            st.session_state.authenticated = True
            st.rerun()
        else:
            st.error("Senha incorreta!")

    return False

if not check_password():
    st.stop()

import streamlit as st
from datetime import datetime

# ==========================================
# 1. CONFIGURAÇÃO VISUAL E CORES (TEMA ROMÂNTICO)
# ==========================================
st.set_page_config(
    page_title="Para a minha  Princess ❤️",
    page_icon="🌹",
    layout="centered"
)

# Customizando as cores com CSS para deixar tudo em tons de rosa e vermelho
st.markdown("""
    <style>
    .main {
        background-color: #FFF0F5; /* Fundo rosa bem clarinho */
    }
    h1 {
        color: #C71585; /* Rosa choque nos títulos */
        text-align: center;
        font-family: 'Helvetica Neue', sans-serif;
    }
    p {
        color: #4A4A4A;
        text-align: center;
        font-size: 1.1rem;
    }
    div.stButton > button:first-child {
        background-color: #FF1493; /* Botão Rosa */
        color: white;
        border-radius: 20px;
        padding: 10px 24px;
        font-weight: bold;
        border: none;
        display: block;
        margin: 0 auto;
    }
    div.stButton > button:first-child:hover {
        background-color: #FF69B4;
        color: white;
    }
    </style>
""", unsafe_allow_html=True)

# ==========================================
# 2. CONTEÚDO PRINCIPAL
# ==========================================

st.title("💖Para a Mulher da Minha Vida💕")
st.write("Fiz esse site totalmente pra vc mb.")

# Uma linha divisória bonitinha
st.markdown("<h3 style='text-align: center; color: #DB7093;'>❖ ─── ✦ ─── ❖</h3>", unsafe_allow_html=True)

# ==========================================
# 3. CONTADOR DE TEMPO JUNTOS
# ==========================================
st.markdown("<h3 style='text-align: center; color: #C71585;'>⏳ Nosso Tempo Juntos</h3>", unsafe_allow_html=True)

# ⚠️ AJUSTE AQUI: Coloque o ano, mês e dia em que vocês começaram a namorar!
data_que_a_gente_se_conheceu = datetime(2025, 6, 20) # Exemplo: 12 de Junho de 2024
hoje = datetime.now()
dias_juntos = (hoje - data_que_a_gente_se_conheceu).days

st.markdown(f"<p style='font-size: 1.3rem; font-weight: bold;'>Já se passaram <b>{dias_juntos} dias</b> desde que a minha vida ficou muito mais feliz ao seu lado! 🥰</p>", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ==========================================
# 4. NOSSO MOMENTOS / MOTIVOS PARA TE AMAR
# ==========================================
with st.expander("❤️ Clique aqui para ver 4 coisas que eu mais amo em você"):

    st.write("😍 **1. A sau voz:** amo ouvir vc falando, me deixa em paz e muito feliz, as vezes vc não" \
    "quer fala nada, sei como é porem amo de verdade ouvir vc falando oq aconteceu no seu dia cada detalhe" \
    "oq te deixou feliz ou triste tudo mesmo ")

    st.write("💕 **2. Seu Jeitinho:** o seu jeitinho que eu falo e do seu sorriso bobo da sua risada q"
    "me aquece de um jeito que não sei nem explicar, o seu cabelo tambem vc fica horas cuidando dele e ele sempre"
    "fica lindo, muito perfeitinho igual vc, queria sentir o cheiro dele e o seu de pertinho .")

    st.write("😘 **3. Seu estresse:** Vc e sempre gentil comigo, as vezer eu te estreso mas não é pq eu quis"
    "eu q sou lerdo mesmo ou as vezes não prestei atenção. .")

    st.write("😊 **4. Seu corpinho:** MEUUUU DEUUSSS VC E MUITO TOTOSA AMOR NÂO DA PRA RESISTIR "
    "QUERO TER FI COM VC ohh 😭 é depois q a gente se aproximo e eu to te conhecendo melhor, e vc tambem"
    "eu fico mais feliz com isso, e mas posso esperar pra chegar o dia q eu vou está do seu lado, feliz que vc realisou"
    " seu sonho, na vdd nosso pq a parti do momento q eu escolhi vc e vc fez o mesmo, o nosso sonhos começou a ser o mesmo 😭💕. .")

    st.write("🥰 **Bonus. Nosso tempo:** esse dia foi o que a gente se conheceu eu ainda lembro de quase tudo" \
"foi na panic eu era de acolhimento e vc tava indo pra recrutamento, porem a gente se afastou e eu nem me dei conta disso,]" \
"porem vc me mandou mensagem muito triste querendo ir embora oficialmente, porem eu seguirei vc, e te abracei, pq não queria dx vc ir denovo e ainda não irei deixa tão facil" \
" e eu ter te conhecido, não me arrependo disso nem um pouco fico muito feliz na verdade meu AMOR SE VC SOUBESE DE QUANTAS VEZES EU CHOREI POR MEDO DE TER PERDE, mas sei q isso não vai acontecer," \
" so vou te perde quando vc não ser mais minha namorada é passar a ser minha esposa e depois a mãe dos nossos filho, e ainda sim vou ter vc do meu lado sempre, EU TE AMO MUITO AMOR ❤️💕  "
    ".")
# ==========================================
# 5. SURPRESA INTERATIVA (BOTÃO DE AMOR)
# ==========================================
st.markdown("<br>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center;'>Clique no botão abaixo para receber um carregamento de amor:</p>", unsafe_allow_html=True)

if st.button("Clique Aqui, Amor! 💝"):
    st.snow() # Isso faz cair uma "neve" na tela, que no nosso tema rosa parecem pétalas caindo!
    st.markdown("<h2 style='text-align: center; color: #FF1493;'>Eu Te Amo mas de um jeito tanto que é de uma forma Imensurável 🐻❤️</h2>", unsafe_allow_html=True)
    st.balloons() # Solta balões para comemorar

import streamlit as st

