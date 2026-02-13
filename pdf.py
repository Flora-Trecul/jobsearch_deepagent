import os
from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI
from langchain_community.document_loaders import PyPDFLoader

load_dotenv(override=True)
model = ChatMistralAI(model="mistral-small-2506", api_key=os.getenv("MISTRAL_API_KEY"))

job_text = """Venez grandir avec Leroy Merlin !

A la recherche d’une alternance sur la mission de Machine Learning Engineer ? Et si c’était chez Leroy Merlin?

Suivez-nous, on vous emmène découvrir de quoi elle sera faite si vous la réalisez chez nous…

🌟 LE CONTEXTE

Vous intégrez une équipe IA transverse, dont la mission est de mettre l’IA au service des métiers de Leroy Merlin, dans un souci d’optimisation des process.

L’enjeu actuel est d’explorer les solutions techniques du marché pour trouver la meilleure et la partager au sein du collectif, en prenant en compte les complexités des métiers.

🎯 VOTRE MISSION

    Comprendre et répondre aux enjeux du sujet, en synergie avec notre AI partenaire S’approprier la stack technique de l’entreprise Veille sur les solutions du marché Présenter et faire valider l’architecture technique proposée à l’équipe Implémenter la solution via du code python Fournir un code compréhensible, documenté, et en accord avec les standards de l’équipe et du marché Proposer une industrialisation du sujet


🥇 VOTRE PROFIL

Vous préparez un diplôme de niveau Bac+5, avec une spécialisation en Data/Machine Learning.

    Maîtrise de Python et SQL, appuyée par un bon bagage mathématique (stats, probas).
    Vous dépassez le stade du notebook ; vous avez le souci du code propre, de l'architecture et de l'industrialisation (CI/CD, Docker).
    Capacité à prendre de la hauteur pour comprendre comment votre modèle s'intègre dans une stack complète (Cloud/GCP, API, Data pipelines).
    Curiosité marquée pour la GenAI (LLM, Agents), les bases de données modernes et le MLOps.
    Du bon sens et du pragmatisme pour analyser les résultats et proposer des solutions techniques viables en production.


🌍 NIVEAU D’ANGLAIS

Intermédiaire B1

📄 MODALITÉS CONTRACTUELLES

    Type de contrat : Alternance
    Date de démarrage souhaitée : Septembre 2026
    Durée : 1 an 
    Rythme idéal : 3 semaines en entreprise/ 1 jour en école ou 4 jours en entreprise / 1 jour en école
    Évolution possible : CDI à l’issue de l’alternance


🤩 Les 5 bonnes raisons de réaliser son alternance avec Leroy Merlin 

    Une ambiance de dingue dans l'entreprise, où le sentiment d'appartenance est vécu dès le 1er jour ! 
    Le droit à l'erreur, d'autant plus quand on est en alternance ! Parce que les erreurs font partie de l’apprentissage, chez nous la prise d'initiative est encouragée et fait partie de notre quotidien 
    Un accompagnement unique et sur-mesure, pour accompagner chaque alternant dans la construction de son projet professionnel
    Une entreprise engagée dans l'Habitat de demain 
    Des supers avantages : teasing ! Vous pourrez voir le détail dans le paragraphe juste en-dessous.


⏳ Un tremplin pour rejoindre Leroy Merlin en CDI

Notre ambition chez Leroy Merlin est de recruter les alternants qui se sentent bien dans leur mission. Si c’est votre cas, nous serons ravis de vous recruter en CDI, à l’issue de votre alternance !

🥇 Rémunération et avantages

    Un salaire fixe à définir en fonction de votre âge et votre parcours. Il sera versé sur 13 mois et complété par une rémunération variable (Intéressement et Participation aux Bénéfices) qui récompense les efforts collectifs
    Une politique de partage qui permet à 100% de nos collaborateurs d’être actionnaires de l’entreprise
    Un smartphone
    Une mutuelle et autres avantages (logement, transport)
    Des titres restaurant à hauteur de 10€ (soit 150 euros/mois, au prorata du temps de présence en entreprise, dont 60% de prise en charge par l’employeur)
    15% de remise sur les produits et services Leroy Merlin et des prix préférentiels sur 200 produits


 🎯 Processus de recrutement

Quelles vont être les différentes étapes de recrutement ?

    Entretien de 15 min avec la recruteuse pour valider les aspects administratifs (date de début, rythme de l'alternance, transport, etc.)
    Entretien avec votre manager
    Entretien RH Et si vous posiez vos valises chez nous ? Postulez !"""


def analyze_job_offer(job_text: str) -> dict:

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
    {job_text}
    """
    
    response = model.invoke(prompt)
    
    return response.content


file_name = "CV_Flora_TRECUL.pdf"

def analyze_cv(file_name: str) -> dict:
    """Utilise cet outil pour analyser le CV de l'utilisateur et extraire les informations pertinentes."""
    current_dir = os.getcwd()
    file_path = os.path.join(current_dir, 'data', file_name)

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


cv_data = analyze_cv(file_name)
job_data = analyze_job_offer(job_text)

def calculate_job_match(cv_data: dict, job_data: dict) -> dict:
    """
    Compare les données d'un CV et d'une offre d'emploi pour calculer un score de compatibilité.
    Retourne un dictionnaire avec le pourcentage de match et les points de vigilance.
    """
    prompt = f"""
    En tant qu'expert en recrutement, compare les deux profils suivants :
    
    DONNÉES DU CV :
    {cv_data}
    
    DONNÉES DE L'OFFRE :
    {job_data}
    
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

calculate_job_match(cv_data, job_data)