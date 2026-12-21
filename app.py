
import streamlit as st
from pathlib import Path


# ============================================================
# CONFIGURATION DE L'APPLICATION
# ============================================================

st.set_page_config(
    page_title="Agri Analytics BF",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = Path(__file__).resolve().parent
LOGO_PATH = BASE_DIR / "ade.jpg"


# ============================================================
# DESIGN GLOBAL ET NAVIGATION
# ============================================================

st.markdown("""
<style>

/* =========================================
   CONFIGURATION GÉNÉRALE
========================================= */

.main {
    background-color: #f8f9fa;
}

[data-testid="stAppViewContainer"] {
    background-color: #f8f9fa;
}

/* =========================================
   BARRE LATÉRALE
========================================= */

[data-testid="stSidebar"] {
    background: #eef0f4 !important;
    min-width: 250px;
}

[data-testid="stSidebar"] > div:first-child {
    background: #eef0f4 !important;
}

/* Espacement intérieur de la sidebar */

[data-testid="stSidebarContent"] {
    padding-top: 1.5rem;
}

/* =========================================
   TITRE NAVIGATION
========================================= */

[data-testid="stSidebar"] h2 {
    color: blue !important;
    font-size: 1.35rem !important;
    font-weight: 700 !important;
}

/* =========================================
   WIDGET RADIO : NAVIGATION
========================================= */

/* Organisation verticale des options */

[data-testid="stSidebar"] [data-testid="stRadio"]
div[role="radiogroup"] {
    display: flex !important;
    flex-direction: column !important;
    gap: 10px !important;
    width: 100% !important;
}

/* Chaque bouton de navigation */

[data-testid="stSidebar"] [data-testid="stRadio"]
div[role="radiogroup"] > label {

    display: flex !important;
    align-items: center !important;

    width: 100% !important;
    min-height: 48px !important;

    background-color: #4caf50 !important;

    padding: 12px 16px !important;
    margin: 3px 0 !important;

    border-radius: 9px !important;
    border: 1px solid #4caf50 !important;

    color: #ffffff !important;

    font-weight: 500 !important;

    transition: background-color 0.25s ease,
                border-color 0.25s ease,
                transform 0.25s ease !important;
}

/* Texte des boutons */

[data-testid="stSidebar"] [data-testid="stRadio"]
div[role="radiogroup"] > label p {

    color: #ffffff !important;
    font-size: 14px !important;
    font-weight: 500 !important;

}

/* Survol */

[data-testid="stSidebar"] [data-testid="stRadio"]
div[role="radiogroup"] > label:hover {

    background-color: #388e3c !important;
    border-color: #388e3c !important;

    transform: translateX(4px);

}

/* Option sélectionnée */

[data-testid="stSidebar"] [data-testid="stRadio"]
div[role="radiogroup"] > label:has(input:checked) {

    background-color: #388e3c !important;
    border: 2px solid #ff9800 !important;

    color: #ffffff !important;

    box-shadow: 0 3px 7px rgba(0,0,0,0.18) !important;

}

/* Texte de l'option sélectionnée */

[data-testid="stSidebar"] [data-testid="stRadio"]
div[role="radiogroup"] > label:has(input:checked) p {

    color: #ffffff !important;
    font-weight: 700 !important;

}

/* Indicateur radio */

[data-testid="stSidebar"] [data-testid="stRadio"]
div[role="radiogroup"] > label div[data-baseweb="radio"] {

    margin-right: 8px !important;

}

/* Masquer la navigation automatique Streamlit */

[data-testid="stSidebarNav"] {
    display: none !important;
}

/* =========================================
   EN-TÊTE
========================================= */

.header-container {

    background: linear-gradient(
        135deg,
        #1b5e20 0%,
        #2e7d32 50%,
        #4caf50 100%
    );

    padding: 1.5rem 1rem;

    border-radius: 10px;

    margin-bottom: 2rem;

    color: white;

    text-align: center;

    box-shadow: 0 4px 6px rgba(0,0,0,0.1);

    position: relative;

    overflow: hidden;

}

.header-content {

    position: relative;

    z-index: 1;

    text-align: center;

}

.main-title {

    color: white !important;

    margin: 0;

    font-size: 2.5rem;

    font-weight: 700;

    text-shadow: 1px 1px 3px rgba(0,0,0,0.3);

}

.subtitle {

    color: white !important;

    font-size: 1.1rem;

    margin-top: 1rem;

    line-height: 1.6;

}

.tagline {

    background-color: rgba(255,255,255,0.2);

    display: inline-block;

    padding: 0.5rem 1.5rem;

    border-radius: 50px;

    margin-top: 1rem;

    font-size: 0.9rem;

    font-weight: 600;

    color: white;

    border: 1px solid rgba(255,255,255,0.3);

}

/* =========================================
   TITRES
========================================= */

h1, h2, h3 {

    color: #2e7d32;

}

/* =========================================
   CARTES
========================================= */

.card {

    background: white;

    padding: 1.5rem;

    border-radius: 10px;

    box-shadow: 0 2px 4px rgba(0,0,0,0.1);

    border-left: 4px solid #4caf50;

    margin: 10px 0;

}

/* =========================================
   BOUTONS
========================================= */

.stButton button {

    background-color: #4caf50 !important;

    color: white !important;

    border: none !important;

    padding: 10px 20px;

    border-radius: 5px;

    font-weight: 500;

}

.stButton button:hover {

    background-color: #388e3c !important;

    color: white !important;

}

/* =========================================
   RESPONSIVE MOBILE
========================================= */

@media (max-width: 768px) {

    .main-title {
        font-size: 1.8rem;
    }

    .subtitle {
        font-size: 0.95rem;
    }

    .header-container {
        padding: 1rem;
    }

}

</style>
""", unsafe_allow_html=True)


# ============================================================
# EN-TÊTE PERSONNALISÉ
# ============================================================

def render_header():

    col1, col2 = st.columns([3, 1])

    with col1:

        st.markdown("""
        <div class="header-container">

            <div class="header-content">

                <h1 class="main-title">
                    🌾 AGRI ANALYTICS BF 🌾
                </h1>

                <p class="subtitle">
                    Solution Intégrée de Monitoring Agricole :
                    Analyse Historique, Prédictions en Temps Réel
                    et Recommandations Personnalisées par
                    Machine Learning pour les Cultures Céréalières
                </p>

                <div class="tagline">
                    Burkina Faso
                </div>

            </div>

        </div>
        """, unsafe_allow_html=True)

    with col2:

        if LOGO_PATH.is_file():

            st.image(
                str(LOGO_PATH),
                width=350
            )

        else:

            st.markdown("""
            <div style="text-align:center; padding:1rem;">
                <span style="font-size:3em;">🌾</span>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("---")


# ============================================================
# BARRE LATÉRALE DE NAVIGATION
# ============================================================

def render_sidebar():

    st.sidebar.markdown("""
    <div style="
        text-align:center;
        padding:1rem;
        margin-bottom:1.5rem;
    ">

        <h2 style="
            color:blue;
            margin-bottom:1.5rem;
        ">
            🌱 Navigation
        </h2>

    </div>
    """, unsafe_allow_html=True)

    page_options = [
        "🏠 Accueil",
        "📊 Données & Filtres",
        "📈 Visualisations",
        "🔮 Prédictions",
        "📚 Guide"
    ]

    page = st.sidebar.radio(
        "**Sélectionnez une section :**",
        page_options,
        index=0,
        key="navigation_agri"
    )

    return page


# ============================================================
# APPLICATION PRINCIPALE
# ============================================================

def main():

    # Afficher l'en-tête

    render_header()

    # Afficher la navigation

    page = render_sidebar()

    # Chargement des différents modules

    try:

        if page == "🏠 Accueil":

            import accueil

            accueil.show()

        elif page == "📊 Données & Filtres":

            import donnees_filtres

            donnees_filtres.show()

        elif page == "📈 Visualisations":

            import visualisations

            visualisations.show()

        elif page == "🔮 Prédictions":

            import predictions

            predictions.show()

        elif page == "📚 Guide":

            import guide

            guide.show()

    except Exception as e:

        st.error(
            f"Erreur lors du chargement de la page : {str(e)}"
        )

        st.exception(e)

        st.info(
            "Veuillez vérifier que tous les modules "
            "sont correctement importés."
        )


# ============================================================
# LANCEMENT
# ============================================================

if __name__ == "__main__":

    main()
