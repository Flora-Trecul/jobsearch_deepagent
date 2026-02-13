# Objectif

__1.__ Traiter un CV au format .pdf et l'enregistrer en BDD (RAG : Chroma)

__2.__ Récupérer les compétences, expériences et projets du CV

__3.__ A partir de ces infos :
* Calculer la compatibilité d'une offre d'emploi

* Si compatibilité > 80 %, générer un mail de motivation (Skill) + modifier + envoyer ?

* Générer un Readme pour profil GitHub



# Architecture du Deep Agent

* Agent pour analyse du CV
    * RAG (Chroma DB)

* Agent pour analyse d'une offre d'emploi
    * Tool : comparaison des mots-clés et renvoi d'un score de compatibilité

* Agent de génération de mail de motivation
    * SKILL : génération de mail structuré, à partir des caractéristiques de l'offre et du CV

* Agent de génération de Readme
    * SKILL : génération d'un README structuré, à partir des infos du CV

* Agent d'envoi de mail
    * Tool : envoi de mail à un destinataire choisi


# Fonctionnalités du streamlit

* Import d'un CV (analyse automatique)

* Génération d'un readme GitHub

* Import d'une offre d'emploi (lien ou fournir texte ?)

    * Calcul de compatibilité
    
    * Génération de mail (+ possibilité d'envoi ?)