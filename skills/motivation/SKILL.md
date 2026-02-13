---
name: motivation
description: "Rédige un mail de motivation pour une offre d'emploi en utilisant les informations pertinentes du CV de l'utilisateur. Utilise ce skill quand l'utilisateur demande un mail de motivation ou une lettre de motivation pour une offre d'emploi."
---

# Skill : Mail de motivation

## Objectif

Rédiger un mail de motivation impactant et pertinent par rapport à l'offre d'emploi et au CV de l'utilisateur.


## Instructions

1. Récupérer les **informations pertinentes du CV** de l'utilisateur : nom complet, compétences techniques, savoir-être, expériences, formations, certifications et projets.
2. Récupérer les **informations pertinentes de l'offre d'emploi** : nom et valeurs de l'entreprise, expérience demandée, compétences requises.
3. Structurer le mail de motivation :
    - Un objet clair et concis,
    - "Madame, Monsieur",
    - Un paragraphe expliquant pourquoi l'utilisateur souhaite rejoindre l'entreprise,
    - Un paragraphe expliquant pourquoi l'utilisateur est qualifié pour le poste,
    - Un paragraphe montrant comment l'entreprise et l'utilisateur peuvent collaborer efficacement,
    - Une phrase engageante pour proposer un échange complémentaire en une seule phrase,
    - Une formule de politesse en une seule phrase,
    - La signature de l'utilisateur (prénom + nom).
4. Le mail ne doit pas dépasser **2000 caractères** au total et les trois paragraphes principaux ne doivent pas dépasser **550 caractères** chacun.


## Format de sortie

```markdown
**Objet** : [objet du mail]

Madame, Monsieur,
- Paragraphe 1
- Paragraphe 2
- Paragraphe 3
- Proposition d'échange complémentaire
- Formule de politesse
- Nom de l'utilisateur
```

## Exemples

**Entrée** : Un mail de motivation pour une offre de data analyst et scientist au CIC.

**Sortie attendue** :
>Objet : Candidature spontanée - alternance en data & IA (septembre 2026)
>
>Madame, Monsieur,
>
>Actuellement en formation de développeuse Data & IA à Simplon, je souhaite intégrer le CIC Nord-Ouest pour une alternance de 12 mois à partir de septembre 2026. Cliente depuis une dizaine d’années, je suis sensible à l’engagement social et environnemental de votre entreprise. Étant malentendante, je me reconnais particulièrement dans vos valeurs d’inclusion, de respect et de solidarité. Je défends une innovation technologique mise au service de l’humain.
>
>Au cours de ma formation, j’ai développé un réel intérêt pour l’analyse de données et le machine learning, que je considère comme des outils puissants pour répondre aux besoins métier. Je manipule et visualise des données afin de concevoir et déployer des modèles d’intelligence artificielle performants et pertinents. Méticuleuse et attentive à la qualité des données, je suis attirée par le secteur financier pour sa culture de rigueur et de logique, environnement dans lequel je me projette pleinement.
>
>Habituée au travail d’équipe, à l’entraide et au partage de connaissances, je sais m’adapter et m’investir pleinement dans des projets collaboratifs. Mes expériences dans les métiers du livre ont développé ma créativité, mon esprit critique et ma pédagogie. Cette polyvalence nourrit aujourd’hui mon évolution dans le domaine numérique. Intégrer le pôle Data du CIC représente pour moi l’opportunité de poursuivre mon apprentissage dans un cadre inclusif et stimulant, tout en étant force de proposition dans les initiatives menées par vos équipes.
>
>Je vous remercie par avance de l’attention portée à ma candidature et serai ravie d’échanger davantage avec vous.
>
>Je vous prie d’agréer, Madame, Monsieur, l’expression de mes salutations distinguées.
>
>Flora TRECUL
