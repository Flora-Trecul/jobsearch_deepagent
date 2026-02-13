import os
import uuid
import streamlit as st
from agent import jobsearch_agent

st.set_page_config(page_title="Agent de recherche d'emploi", layout="centered")
st.title("Outil de recherche d'emploi")

st.subheader("1. Votre CV")
uploaded_file = st.file_uploader("Chargez votre CV au format PDF", type="pdf")

st.subheader("2. L'offre d'emploi")
job_offer_text = st.text_area("Collez l'offre d'emploi ici :", height = 200)

if st.button("Lancer l'analyse"):
    if uploaded_file is None:
        st.error("Veuillez charger un CV au format PDF.")
    elif not job_offer_text.strip():
        st.error("Veuillez fournir une offre d'emploi.")
    else:
            status_placeholder = st.empty()
            status_placeholder.info("Traitement du CV...")
            import time
            time.sleep(1)

            file_path = None

            try:

                data_dir = os.path.join(os.getcwd(), 'data')
                os.makedirs(data_dir, exist_ok=True)


                file_path = os.path.join(data_dir, uploaded_file.name)

                with open(file_path, "wb") as f:
                    f.write(uploaded_file.getbuffer())

                if not os.path.exists(file_path):
                    status_placeholder.error("Échec du chargement du CV.")
                else:
                    status_placeholder.success(f"Chargement du CV réussi !")
                    time.sleep(1)

                    cv_file_name = uploaded_file.name

                    status_placeholder.info(f"Analyse en cours, cela peut prendre quelques minutes...")

                    config = {'configurable': {'thread_id': str(uuid.uuid4())}}

                    input_payload = {
                        "messages": [
                            {
                                "role": "user", 
                                "content": f"""
                                VOICI LES DONNÉES SOURCES :
                                1. CHEMIN DU CV : {cv_file_name}
                                2. TEXTE DE L'OFFRE : {job_offer_text}
                                
                                MISSION : 
                                Délègue l'analyse du fichier {cv_file_name} à ton subagent analyste 
                                Ensuite, envoie le résultat ET le texte de l'offre {job_offer_text} au comparateur.
                                Puis affiche le résultat de la comparaison.

                                FORMAT DE SORTIE :
                                Reprends le dictionnaire des résultats de la comparaison, founi par le comparateur, et affiche-les point par point :
                                - Score de compatibilité : (% en gras)
                                - Points forts : (liste à puces)
                                - Lacunes identifiées : (liste à puces)
                                - Verdict : (texte brut)
                                RESTE FACTUEL, n'invente rien, reprends uniquement le contenu du dictionnaire fourni par le comparateur.
                                """
                            }
                        ]
                    }

                    response = jobsearch_agent.invoke(input_payload, config)

                    status_placeholder.empty()
                    st.markdown("--------")
                    st.subheader("Rapport de compatibilité")
                    st.markdown(response["messages"][-1].content)

            except Exception as e:
                status_placeholder.error(f"Erreur lors de l'analyse : {e}")
            
            finally:
                if file_path and os.path.exists(file_path):
                    os.remove(file_path)
                    print(f"Nettoyage : {uploaded_file.name} supprimé.")
                        
