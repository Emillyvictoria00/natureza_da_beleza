
import streamlit as st
import datetime
import firebase_admin
from firebase_admin import credentials, firestore

# ==========================================
# CONFIGURAÇÃO DO SITE
# ==========================================
st.set_page_config(
    page_title="Beleza da Natureza",
    page_icon="🌿",
    layout="wide"
)

# ==========================================
# CONEXÃO COM O FIREBASE
# ==========================================
db = None
try:
    if not firebase_admin._apps:
        # Coloque o nome exato do seu arquivo JSON de credenciais do Firebase
        cred = credentials.Certificate("sua-chave-firebase.json")
        firebase_admin.initialize_app(cred)
    db = firestore.client()
except Exception:
    pass

# ==========================================
# ESTILO VISUAL (FUNDO PRETO, VERDE E AZUL)
# ==========================================
st.markdown("""
<style>
.stApp {
    background-color: #090d0b;
    color: #e0e6e4;
}
h1 {
    background: linear-gradient(90deg, #2ecc71, #00d2ff);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    font-weight: 800;
    padding-bottom: 0.3rem;
}
h2 {
    color: #2ecc71 !important;
    font-weight: bold;
}
h3 {
    color: #00d2ff !important;
    font-weight: bold;
}
p, li, label, .stMarkdown {
    color: #e0e6e4 !important;
    line-height: 1.6;
}
section[data-testid="stSidebar"] {
    background-color: #0d1512;
    border-right: 1px solid #1f3a32;
}
div[data-testid="stVerticalBlockBorderWrapper"], div[data-testid="stForm"] {
    background-color: #111b18;
    border: 1px solid #1f3a32 !important;
    border-radius: 16px;
    padding: 1.5rem;
    box-shadow: 0 4px 20px rgba(0, 210, 255, 0.08);
    margin-bottom: 1.5rem;
}
input, textarea, select {
    background-color: #090d0b !important;
    color: #ffffff !important;
    border: 1px solid #2ecc71 !important;
    border-radius: 8px !important;
}
div.stButton > button, div[data-testid="stFormSubmitButton"] > button {
    background: linear-gradient(90deg, #2ecc71, #00d2ff);
    color: #090d0b !important;
    border-radius: 12px;
    font-weight: 800;
    padding: 0.6rem 1.5rem;
    border: none;
}
div.stButton > button:hover, div[data-testid="stFormSubmitButton"] > button:hover {
    box-shadow: 0 0 15px rgba(46, 204, 113, 0.6);
}
.stImage img {
    border-radius: 12px;
    border: 1px solid #1f3a32;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# INFORMAÇÕES DO PROJETO
# ==========================================
NOME_SITE = "🌿 Beleza da Natureza"
DESCRICAO = "Explorando as maravilhas do nosso planeta: florestas, oceanos, montanhas, vida marinha e biodiversidade."
AUTOR = "Emilly Victoria Silva Cassimiro"

POSTS = [
    {
        "titulo": "🌳 Florestas: Os Pulmões e Reguladores do Mundo",
        "autor": EMILLY SILVA,
        "imagens": ["floresta.jpg", "floresta2.jpg"],
        "legendas": ["Biodiversidade e flora exuberante", "Rios voadores e umidade das matas"],
        "texto": (
            "As florestas são ecossistemas fundamentais para a manutenção da vida na Terra. Elas absorvem milhões de toneladas "
            "de gás carbônico (CO₂) todos os anos, ajudando a frear o aquecimento global, além de liberarem oxigênio essencial "
            "para a respiração dos seres vivos. Mais de 80% de toda a biodiversidade terrestre vive nas florestas.\n\n"
            "No Brasil, temos a Floresta Amazônica, a maior floresta tropical do planeta, com cerca de 5,5 milhões de km². "
            "Um fenômeno fascinante que ocorre nela são os chamados 'rios voadores': as árvores bombeiam água do solo para a "
            "atmosfera em forma de vapor, criando massas de ar úmidas que levam chuvas para diversas regiões da América do Sul."
        ),
        "destaque": "💡 Dado importante: Uma única árvore adulta pode absorver até 22 kg de CO₂ por ano e liberar oxigênio suficiente para duas pessoas."
    },
    {
        "titulo": "🌊 Oceanos e Vida Marinha: O Coração Azul do Planeta",
        "autor": EMILLY SILVA,
        "imagens": ["oceano.jpg", "vida_marinha.jpg"],
        "legendas": ["A imensidão azul que cobre 71% da Terra", "Recifes de corais e biodiversidade marinha"],
        "texto": (
            "Os oceanos cobrem cerca de 71% da superfície terrestre e contêm 97% de toda a água do planeta. Muito além de abrigarem "
            "criaturas incríveis — desde microscópicos plânctons até a gigantesca baleia-azul —, os mares são os verdadeiros responsáveis "
            "por mais de 50% do oxigênio que respiramos, produzido principalmente pelas algas marinhas e pelo fitoplâncton.\n\n"
            "Apesar de sua importância vital, apenas cerca de 5% dos oceanos foram explorados pelos seres humanos. Hoje, o maior desafio "
            "da vida marinha é a poluição por plásticos e o aquecimento das águas, que ameaçam os recifes de corais e milhares de espécies. "
            "Preservar os oceanos é garantir o equilíbrio climático e o futuro de toda a humanidade."
        ),
        "destaque": "⚠️ Alerta ambiental: Estima-se que milhões de toneladas de plástico cheguem aos oceanos todos os anos, afetando diretamente tartarugas, peixes e aves marinhas."
    },
    {
        "titulo": "⛰️ Montanhas: As Torres de Água da Terra",
        "autor": EMILLY SILVA,
        "imagens": ["montanha.jpg", "montanha2.jpg"],
        "legendas": ["Picos nevados e reservas de água doce", "Paisagens de altitude e ecossistemas únicos"],
        "texto": (
            "As cadeias montanhosas ocupam cerca de 25% da superfície continental e são conhecidas como as 'torres de água do mundo'. "
            "Isso acontece porque o gelo e a neve acumulados em seus picos derretem gradualmente, alimentando os principais rios que "
            "abastecem bilhões de pessoas nas regiões mais baixas.\n\n"
            "Além de funcionarem como barreiras naturais que influenciam os ventos e o clima global, as montanhas abrigam espécies "
            "adaptadas a condições extremas de frio e altitude. Enquanto o Monte Everest é o ponto mais alto acima do nível do mar "
            "(8.848 metros), o vulcão Mauna Kea, no Havaí, supera os 10.200 metros se medido desde sua base no fundo do oceano."
        ),
        "destaque": "❄️ Curiosidade: Mais da metade da população mundial depende da água doce que nasce nas regiões montanhosas."
    },
    {
        "titulo": "🌸 Curiosidades Surpreendentes da Natureza",
        "autor": EMILLY SILVA,
        "imagens": ["arvore_curiosidade.jpg", "natureza_extra.jpg"],
        "legendas": ["A inteligência silenciosa das plantas", "A força de regeneração dos ecossistemas"],
        "texto": (
            "A natureza possui mecanismos de comunicação e sobrevivência que parecem ficção científica. Pesquisas mostram que árvores "
            "de uma mesma floresta se comunicam e compartilham nutrientes através de uma rede subterrânea de fungos conectada às suas raízes, "
            "apelidada pelos cientistas de 'Wood Wide Web' (a internet das florestas).\n\n"
            "Além disso, algumas plantas emitem sons ultrassônicos (inaudíveis para o ouvido humano) quando estão sofrendo estresse por "
            "falta de água ou cortes. Esses detalhes mostram como cada ser vivo está interligado e como a natureza possui uma capacidade "
            "extraordinária de se regenerar quando é respeitada e protegida."
        ),
        "destaque": "🌱 Você sabia? As florestas de mangue armazenam até quatro vezes mais carbono por hectare do que as florestas tropicais terrestres."
    }
]

# ==========================================
# CABEÇALHO
# ==========================================
st.title("Beleza da Natureza")
st.write("Um espaço para contemplar, entender e proteger a beleza da natureza. Porque ela não é um lugar para visitar, ela é o nosso lar.")
st.divider()

# ==========================================
# MENU DE NAVEGAÇÃO
# ==========================================
def new_func():
    st.info("💡 *'A natureza não é um lugar para visitar. É o lar.'* — Wendell Berry")

with st.sidebar:
    st.header("Menu")
    pagina = st.radio(
        "Escolha uma página:",
        ["Início", "Sobre", "Contato"]
    )
    st.divider()
    new_func()
    st.write("**Projeto Final 2026**")
    st.write("Curso de Programação Web — GRACE ICMC USP")

# ==========================================
# PÁGINA INICIAL
# ==========================================
if pagina == "Início":
    st.header("💚 Bem-vindo ao nosso passeio pela Terra!")
    
    col_banner1, col_banner2 = st.columns(2)
    with col_banner1:
        st.image("inicio.jpg", caption="A beleza e a harmonia dos ecossistemas naturais", use_container_width=True)
    with col_banner2:
        st.image("inicio2.jpg", caption="Preservar a biodiversidade é cuidar do nosso futuro", use_container_width=True)

    st.write(
        "O nosso planeta é um sistema vivo extraordinário, composto por florestas exuberantes, oceanos profundos "
        "e cheios de mistérios, montanhas majestosas e uma biodiversidade que sustenta toda a vida na Terra. "
        "Este portal foi desenvolvido para despertar a curiosidade, compartilhar conhecimento científico de forma acessível "
        "e incentivar a conscientização ambiental."
    )

    st.subheader("📚 Publicações e Descobertas")
    pesquisa = st.text_input("Pesquisar publicações por palavra-chave (ex: Florestas, Oceanos, Plástico, Montanhas):")

    for post in POSTS:
        if pesquisa.lower() in post["titulo"].lower() or pesquisa.lower() in post["texto"].lower():
            with st.container(border=True):
                st.subheader(post["titulo"])
                st.caption(f"✍️ Escrito por: {post['autor']}")
                
                # Exibe duas imagens lado a lado para enriquecer o visual
                col1, col2 = st.columns(2)
                with col1:
                    st.image(post["imagens"][0], caption=post["legendas"][0], use_container_width=True)
                with col2:
                    st.image(post["imagens"][1], caption=post["legendas"][1], use_container_width=True)


                st.write(post["texto"])
