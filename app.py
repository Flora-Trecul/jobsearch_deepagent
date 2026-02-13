import os
import uuid
import streamlit as st
from agent import jobsearch_agent

st.set_page_config(page_title='Agent de recherche d\'emploi', layout='centered')
st.title('Outil de recherche d\'emploi')

st.subheader('1. Votre CV')
uploaded_file = st.file_uploader('Chargez votre CV au format PDF', type='pdf')

st.subheader('2. L\'offre d\'emploi')
job_offer_text = st.text_area('Collez l\'offre d\'emploi ici :', height = 200)

col1, col2 = st.columns(2)

with col1:
    btn_score = st.button('Comparer le CV et l\'offre')

with col2:
    btn_mail = st.button('Générer un mail de motivation')

if btn_score or btn_mail:
    if uploaded_file is None:
        st.error('Veuillez charger un CV au format PDF.')
    elif not job_offer_text.strip():
        st.error('Veuillez fournir une offre d\'emploi.')
    else:
        status_placeholder = st.empty()
        status_placeholder.info('Traitement du CV...')
        import time
        time.sleep(1)

        file_path = None

        try:

            data_dir = os.path.join(os.getcwd(), 'data')
            os.makedirs(data_dir, exist_ok=True)

            file_path = os.path.join(data_dir, uploaded_file.name)

            with open(file_path, 'wb') as f:
                f.write(uploaded_file.getbuffer())

            status_placeholder.success(f'Chargement du CV réussi !')
            time.sleep(1)

            cv_file_name = uploaded_file.name

            config = {'configurable': {'thread_id': str(uuid.uuid4())}}

            if btn_score:

                status_placeholder.info(f'Analyse en cours, cela peut prendre un moment...')

                input_payload = {
                    'messages': [
                        {
                            'role': 'user', 
                            'content': f'''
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
                            '''
                        }
                    ]
                }

            
            else:

                status_placeholder.info(f'Génération du mail en cours, cela peut prendre un moment...')

                input_payload = {
                    'messages': [
                        {
                            'role': 'user', 
                            'content': f'''
                            VOICI LES DONNÉES SOURCES :
                            1. CHEMIN DU CV : {cv_file_name}
                            2. TEXTE DE L'OFFRE : {job_offer_text}
                            
                            MISSION : 
                            Délègue l'analyse du fichier {cv_file_name} à ton subagent analyste 
                            Ensuite, envoie le résultat ET le texte de l'offre {job_offer_text} au comparateur.
                            Puis utilise les données du CV, les données de l'offre et le résultat de la comparaison pour générer un mail de motivation pertinent, personnalisé et convaincant en utilisant tes skills.

                            FORMAT DE SORTIE :
                            Respecte les instructions de tes skills.
                            RESTE FACTUEL, n'invente rien, reprends uniquement le contenu des dictionnaires fournis par l'analyste et le comparateur.
                            '''
                        }
                    ]
                }

            response = jobsearch_agent.invoke(input_payload, config)

            status_placeholder.empty()
            st.markdown('-------- Résultat --------')
            st.markdown(response['messages'][-1].content)


        except Exception as e:
            status_placeholder.error(f'Erreur lors de l\'analyse : {e}')
        
        finally:
            if file_path and os.path.exists(file_path):
                os.remove(file_path)
                print(f'Nettoyage : {uploaded_file.name} supprimé.')
                    
