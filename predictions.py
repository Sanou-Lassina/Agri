
import streamlit as st
import pandas as pd
import joblib
import plotly.express as px
import textwrap

from pathlib import Path
from datetime import datetime


# ============================================================
# CONFIGURATION DES CHEMINS
# ============================================================

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model_rendement.pkl"


# ============================================================
# CHARGEMENT DU MODÈLE
# ============================================================

@st.cache_resource(show_spinner="Chargement du modèle de prédiction...")
def load_model():

    if not MODEL_PATH.is_file():
        raise FileNotFoundError(
            f"Le fichier du modèle est introuvable : {MODEL_PATH}"
        )

    try:
        model = joblib.load(MODEL_PATH)
        return model

    except Exception as e:
        raise RuntimeError(
            f"Erreur de chargement du modèle : "
            f"{type(e).__name__}: {e}"
        ) from e


# ============================================================
# MODULE PRINCIPAL
# ============================================================

def show():

    # ========================================================
    # STYLES CSS
    # ========================================================

    st.markdown("""
    <style>

    .section-header {
        font-size: 1.8rem;
        color: #2E86AB;
        margin: 1.5rem 0 1rem 0;
        border-bottom: 2px solid #2E86AB;
        padding-bottom: 0.5rem;
    }

    .prediction-card {
        background: linear-gradient(
            135deg, #667eea 0%, #764ba2 100%
        );
        color: white;
        padding: 2rem;
        border-radius: 15px;
        text-align: center;
        margin: 1rem 0;
    }

    .metric-card {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        text-align: center;
        margin: 0.5rem;
    }

    .metric-value {
        font-size: 2rem;
        font-weight: bold;
        color: #2E86AB;
        margin: 0.5rem 0;
    }

    .metric-label {
        font-size: 1rem;
        color: #666;
        margin-bottom: 0.5rem;
    }

    .comparison-positive {
        color: #28a745;
        font-weight: bold;
    }

    .comparison-negative {
        color: #dc3545;
        font-weight: bold;
    }

    </style>
    """, unsafe_allow_html=True)

    # ========================================================
    # TITRE
    # ========================================================

    st.markdown(
        '<div class="section-header">'
        '🔮 Prédiction du Rendement'
        '</div>',
        unsafe_allow_html=True
    )

    st.info("""
    🎯 Ce module utilise un modèle de machine learning
    (Random Forest) entraîné sur les données historiques
    de 1996 à 2022 pour prédire les rendements céréaliers
    en fonction des paramètres climatiques et agronomiques.
    """)

    # ========================================================
    # CHARGEMENT DU MODÈLE
    # ========================================================

    try:
        model = load_model()

    except Exception as e:
        st.error("❌ Impossible de charger le modèle de prédiction.")
        st.exception(e)

        st.warning(
            "Vérifiez la présence du fichier "
            "'model_rendement.pkl' et la compatibilité "
            "des versions de Python, Scikit-learn et NumPy."
        )
        return

    # ========================================================
    # FORMULAIRE DE SAISIE
    # ========================================================

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("📝 Paramètres d'Entrée")

        region = st.selectbox(
            "Région",
            [
                'Sahel',
                'Centre',
                'Boucle du Mouhoun',
                'Centre-Sud',
                'Centre-Nord',
                'Hauts-Bassins',
                'Cascades',
                'Plateau Centrale',
                'Est',
                'Centre-Ouest',
                'Nord',
                'Sud-Ouest'
            ]
        )

        cereale = st.selectbox(
            "Type de Céréale",
            [
                'Arachide',
                'Coton',
                'Maïs',
                'Mil',
                'Nebié',
                'Riz',
                'Sorgho'
            ]
        )

        annee = st.number_input(
            "Année de projection",
            min_value=2023,
            max_value=2030,
            value=2023,
            step=1
        )

        superficie = st.number_input(
            "Superficie cultivée (ha)",
            min_value=0.0,
            value=100000.0,
            step=500.0
        )

    with col2:

        st.subheader("🌤️ Conditions Climatiques")

        temperature = st.slider(
            "Température moyenne annuelle (°C)",
            15.0, 40.0, 30.0, 0.5
        )

        precipitation = st.slider(
            "Précipitations moyennes annuelles (mm)",
            0.0, 1000.0, 200.0, 10.0
        )

        nb_jour_pluie = st.slider(
            "Nombre de jours moyen annuel de pluie",
            0, 360, 80
        )

        humidite = st.slider(
            "Humidité relative moyenne annuelle (%)",
            0.0, 100.0, 65.0, 1.0
        )

        vent = st.slider(
            "Vitesse du vent moyen annuel (km/h)",
            0.0, 50.0, 22.0, 1.0
        )

        ensoleillement = st.slider(
            "Durée moyenne d'ensoleillement (heures/jour)",
            0.0, 12.0, 6.0, 0.5
        )

    # ========================================================
    # BOUTON DE PRÉDICTION
    # ========================================================

    if st.button(
        "🎯 Calculer la Prédiction",
        type="primary",
        use_container_width=True
    ):

        # Vérification de la superficie

        if superficie <= 0:
            st.warning(
                "⚠️ La superficie cultivée doit être supérieure à zéro."
            )
            return

        # Construction des données d'entrée

        input_data = pd.DataFrame({

            'Région': [region],
            'Céréale': [cereale],
            'Année': [annee],
            'Superficie': [superficie],
            'Température': [temperature],
            'Précipitation': [precipitation],
            'Nombre_Jour_Pluie': [nb_jour_pluie],
            'Humidité': [humidite],
            'Vitèsse_Vent': [vent],
            'Durée_Ensoleillement': [ensoleillement]

        })

        try:

            # ================================================
            # PRÉDICTION
            # ================================================

            prediction = model.predict(input_data)

            if len(prediction) == 0:
                raise ValueError(
                    "Le modèle n'a retourné aucune prédiction."
                )

            production_totale_region = float(prediction[0])

            if not pd.notna(production_totale_region):
                raise ValueError(
                    "La prédiction obtenue n'est pas une valeur valide."
                )

            # ================================================
            # CALCUL DU RENDEMENT
            # ================================================

            rendement_par_ha = (
                production_totale_region / superficie
            )

            # ================================================
            # AFFICHAGE DES RÉSULTATS
            # ================================================

            st.markdown(
                '<div class="section-header">'
                '📊 Résultats de la Prédiction'
                '</div>',
                unsafe_allow_html=True
            )

            col1, col2 = st.columns(2)

            # ================================================
            # CARTE DE PRODUCTION
            # ================================================

            with col1:

                st.markdown(
                    textwrap.dedent(f"""
                    <div class="metric-card">

                        <div class="metric-label">
                            Production prédite de la région
                        </div>

                        <div class="metric-value">
                            {production_totale_region:,.2f}
                        </div>

                        <div>tonnes</div>

                    </div>
                    """),
                    unsafe_allow_html=True
                )

            # ================================================
            # CARTE DE RENDEMENT
            # ================================================

            with col2:

                st.markdown(
                    textwrap.dedent(f"""
                    <div class="metric-card">

                        <div class="metric-label">
                            Rendement estimé par hectare
                        </div>

                        <div class="metric-value">
                            {rendement_par_ha:,.2f}
                        </div>

                        <div>tonnes/ha</div>

                    </div>
                    """),
                    unsafe_allow_html=True
                )

            # ================================================
            # GRAPHIQUE DES RÉSULTATS
            # ================================================

            st.subheader("📈 Synthèse de la prédiction")

            resultat_df = pd.DataFrame({

                "Indicateur": [
                    "Production totale",
                    "Rendement par hectare"
                ],

                "Valeur": [
                    production_totale_region,
                    rendement_par_ha
                ]

            })

            fig = px.bar(
                resultat_df,
                x="Indicateur",
                y="Valeur",
                color="Indicateur",
                title="Résultats estimés de la production agricole",
                text_auto=".2f"
            )

            fig.update_layout(
                showlegend=False,
                template="plotly_white",
                yaxis_title="Valeur estimée",
                xaxis_title=""
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            # ================================================
            # TÉLÉCHARGEMENT DES RÉSULTATS
            # ================================================

            rapport = pd.DataFrame({

                "Région": [region],
                "Céréale": [cereale],
                "Année": [annee],
                "Superficie (ha)": [superficie],
                "Température (°C)": [temperature],
                "Précipitations (mm)": [precipitation],
                "Jours de pluie": [nb_jour_pluie],
                "Humidité (%)": [humidite],
                "Vent (km/h)": [vent],
                "Ensoleillement (h/jour)": [ensoleillement],

                "Production prédite (tonnes)": [
                    production_totale_region
                ],

                "Rendement (tonnes/ha)": [
                    rendement_par_ha
                ]

            })

            st.download_button(
                label="📥 Télécharger les résultats (CSV)",
                data=rapport.to_csv(
                    index=False
                ).encode("utf-8-sig"),
                file_name="prediction_rendement_agricole.csv",
                mime="text/csv"
            )

            st.success(
                "✅ Prédiction réalisée avec succès !"
            )

        except Exception as e:

            st.error(
                "❌ Erreur lors de l'exécution de la prédiction."
            )

            st.exception(e)

            st.info(
                "Vérifiez que les variables saisies correspondent "
                "aux caractéristiques attendues par le modèle."
            )

    # ========================================================
    # INFORMATIONS SUR LES RÉSULTATS
    # ========================================================

    with st.expander("ℹ️ À propos de ces résultats"):

        st.markdown(f"""
        **Interprétation des résultats :**

        Cette prédiction fournit une estimation régionale
        du rendement de **{cereale}** dans la région
        **{region}** pour l'année **{annee}**.

        **Points clés :**

        - ✅ Prédiction régionale : spécifique à {region}.
        - ✅ Basée sur le climat : température ({temperature}°C),
          précipitations ({precipitation} mm), etc.
        - ✅ Modèle statistique : entraîné sur les données
          historiques de 1996 à 2022.
        - ⚠️ Estimation : à utiliser pour la planification,
          pas comme garantie.

        **Utilisation recommandée :**

        Planification agricole, estimation des besoins en intrants
        et projection des récoltes.
        """)
