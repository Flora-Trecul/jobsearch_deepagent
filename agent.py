import os
from dotenv import load_dotenv
from langchain.tools import tool
from deepagents import create_deep_agent
from deepagents.backends import FilesystemBackend
from langgraph.checkpoint.memory import MemorySaver
from langchain_mistralai.chat_models import ChatMistralAI
from langchain_community.document_loaders import PyPDFLoader
# from langchain_chroma import Chroma

load_dotenv(override=True)
model = ChatMistralAI(model="mistral-small-2506", api_key=os.getenv("MISTRAL_API_KEY"))
skills_dir = os.path.join(os.getcwd(), 'skills')
checkpointer = MemorySaver()



# Subagent 1 : Analyste de CV

@tool
def analyze_cv(cv_file_name: str) -> dict:
    """Utilise cet outil pour analyser le CV de l'utilisateur et extraire les informations pertinentes."""
    current_dir = os.getcwd()
    file_path = os.path.join(current_dir, 'data', cv_file_name)

    print(f"--- Tentative d'ouverture du fichier : {file_path} ---")

    if not os.path.exists(file_path):
        return {"error": f"Le fichier est introuvable au chemin : {file_path}"}

    loader = PyPDFLoader(file_path)
    loaded_cv = loader.load()
    full_text_cv = '\n'.join([page.page_content for page in loaded_cv])

    prompt = f"""
        Analyse le texte du CV ci-dessous et extrais les informations suivantes sous forme de dictionnaire Python uniquement.
        Format attendu :
        {{
            'prenom_nom': '',
            'competences_techniques': [],
            'savoir_etre': [],
            'experiences': [],
            'formation': [],
            'certifications': [],
            'projets': []
        }}
        
        Texte du CV :
        {full_text_cv}
        """

    response = model.invoke(prompt)

    return response.content


cv_analyst_subagent = {
    'name': 'cv-analyst-agent',
    'description': 'Analyse du CV de l\'utilisateur pour extraire les informations pertinentes.',
    'system_prompt': """Tu es un expert en analyse de CV. Ta SEULE mission est d'utiliser l'outil 'analyze_cv'.
    Une fois que l'outil te répond, tu DOIS copier-coller l'intégralité du dictionnaire reçu dans ta réponse finale au Chef de projet.
    Ne dis pas 'J'ai fini', donne directement les données.""",
    'tools': [analyze_cv]
}


# Subagent 2 : Comparateur de CV et offre d'emploi

@tool
def analyse_job_offer(job_offer_text: str) -> dict:
    """Utilise cet outil pour extraire les compétences (techniques et savoir-être), expériences et formations requises d'une offre d'emploi. Retourne un dictionnaire structuré avec ces informations."""
    print(f"--- Tentative d'analyse de l'offre d'emploi ---")

    prompt = f"""
    Analyse le texte de l'offre d'emploi ci-dessous et extrais les informations suivantes sous forme de dictionnaire Python uniquement.
    Format attendu :
    {{
        "nom_entreprise": "",
        "valeurs": [],
        "experience_requise": '',
        "formation_demandee": '',
        "competences_techniques": [],
        "savoir_etre": []
    }}

    Texte de l'offre :
    {job_offer_text}
    """
    
    response = model.invoke(prompt)

    return response.content

@tool
def calculate_job_match(cv_dict: dict, job_offer_dict: dict) -> dict:
    """Utilise cet outil pour comparer les données d'un CV et d'une offre d'emploi pour calculer un score de compatibilité en pourcentages. Retourne un dictionnaire avec le score, les points forts, les lacunes et un verdict global."""

    prompt = f"""
    En tant qu'expert en recrutement, compare les deux profils suivants :
    
    DONNÉES DU CV :
    {cv_dict}
    
    DONNÉES DE L'OFFRE :
    {job_offer_dict}
    
    Calcule un score de compatibilité (0 - 100 %, où 100 % signifie que tous les critères de l'offre d'emploi sont présents dans le CV de l'utilisateur) et justifie-le.
    Réponds exclusivement sous ce format dictionnaire :
    {{
        'Score de compatibilité': 'X %',
        'Points forts': [],
        'Lacunes identifiées': [],
        'Verdict': 'Court résumé de la pertinence'
    }}
    """
    
    response = model.invoke(prompt)

    return response.content


comparator_subagent = {
    'name': 'comparator-agent',
    'description': 'Comparaison du CV de l\'utilisateur avec une offre d\'emploi pour générer un score de compatibilité.',
    'system_prompt': """Tu es un expert en recrutement. Ta première étape est TOUJOURS d'utiliser l'outil 'analyse_job_offer' sur le texte que le chef de projet te donne. Tu ne dois jamais comparer de tête, utilise tes outils. Une fois que tu as le dictionnaire de l'offre d'emploi, tu DOIS utiliser l'outil 'calculate_job_match' avec les deux dictionnaires (celui du CV reçu du chef de projet et celui de l'offre d'emploi que tu viens d'analyser).
    Tu DOIS ensuite copier-coller l'intégralité des dictionnaires dans ta réponse finale au Chef de projet.
    Ne dis pas 'J'ai fini', donne directement les données.""",
    'tools': [analyse_job_offer, calculate_job_match]
}

# Agent principal avec 3 subagents

jobsearch_agent = create_deep_agent(
    model = model,
    subagents = [cv_analyst_subagent, comparator_subagent],
    skills = [skills_dir],
    backend = FilesystemBackend(root_dir = os.getcwd()),
    checkpointer = checkpointer,

    system_prompt = """Tu es un chef de projet rigoureux. Tu ne dois JAMAIS inventer d'informations Voici ta procédure stricte :
    1. APPEL ANALYSTE : Donne le nom du fichier PDF au 'cv-analyst-agent'. Attends qu'il te transmette le dictionnaire de données.
    2. APPEL COMPARATEUR : Transmets le texte de l'offre ET le dictionnaire reçu à l'étape 1 au 'comparator-agent'. 
    - Le comparateur DOIT utiliser son tool 'analyse_job_offer' sur le texte.
    - Puis il DOIT utiliser 'calculate_job_match' avec les deux dictionnaires.
    - Attends que le comparateur te transmette le dictionnaire de données et le résultat de la comparaison.
    3. RÉDACTION : Utilise tes skills, le dictionnaire de données du CV, le dictionnaire de données de l'offre d'emploi et le résultat de la comparaison pour rédiger un mail de motivation.
    Si un agent te rend un résultat vide, ne l'invente pas, signale l'erreur."""
)



# result = jobsearch_agent.invoke(input_payload, config = config)


# print(result['messages'][-1].content)