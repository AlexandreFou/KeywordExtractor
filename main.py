from groq import Groq
import os
from dotenv import load_dotenv
from pydantic import BaseModel, ValidationError,Field
from typing import List
import json

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise ValueError("GROQ_API_KEY not found in environment variables.")

client = Groq(api_key=api_key)

class Article(BaseModel):
    title: str
    author: str
    date: str
    source: str
    category: str
    summary: str
    keywords: List[str] = Field(min_items=3, max_items=5)

def extract_article_info(user_input: str):
    SYSTEM_PROMPT = """
    Tu es un extracteur d’article professionnel.
    Tu dois renvoyer STRICTEMENT du JSON valide.
    Pas de texte en dehors du JSON.

    Champs attendus :
    {
        "title": "...",
        "author": "...",
        "date": "...",
        "source": "...",
        "category": "...",
        "summary": "...",
        "keywords": ["...", "...", "..."]
    }

    Règles :
    - keywords = liste de 3 à 5 mots clés.
    - category = un seul mot (exemple : IA, technologie, cinéma).
    - Pas d accents échappés, pas de commentaires.
    - Retourne uniquement le JSON.
    """
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_input}

        ]
    )

    text = response.choices[0].message.content
    print("Réponse brut de Groq :", text)
    try :
        article_data = json.loads(text)
        article = Article.model_validate(article_data)
        print("Article extrait avec succès :")
        print(json.dumps(article.model_dump(), indent=2, ensure_ascii=False))
    except (json.JSONDecodeError, ValidationError) as e:
        print("Erreur lors de l'extraction de l'article :", e)

if __name__ == "__main__":
    sample_input = """
    QuantumLeap secoue le secteur avec un processeur quantique fonctionnant à température ambiante

    Par Camille Durand — Le Journal de la Tech
    Publié le 10 janvier 2025

    L’industrie technologique a retenu son souffle jeudi lorsque QuantumLeap Technologies, une start-up californienne encore méconnue il y a cinq ans, a dévoilé le QLT-1 : le premier processeur quantique conçu pour fonctionner à température ambiante. Une avancée qui, si elle se confirme, pourrait transformer durablement le paysage de l’informatique mondiale.

    Lors d’une conférence très attendue à San Francisco, Ethan Rhodes, PDG de QuantumLeap, a présenté cette innovation comme « un jalon historique comparable à l’arrivée des premiers processeurs multicœurs ». Fruit de huit années de recherche et d’un partenariat international avec des laboratoires européens, le QLT-1 repose sur une architecture hybride combinant calcul classique et qubits stabilisés grâce à une technologie inédite baptisée ThermalQ. Celle-ci permet au processeur de fonctionner sans les coûteux systèmes de refroidissement cryogéniques habituellement nécessaires pour maintenir la cohérence quantique.

    Dans un domaine où la plupart des processeurs quantiques exigent des températures proches du zéro absolu, l’annonce fait figure de rupture majeure. « Si ces performances se confirment, nous pourrions assister à une démocratisation rapide de l’informatique quantique », estime Laura Mendès, chercheuse en architectures de calcul émergentes au CNRS. Les premiers tests effectués dans des universités partenaires montrent des gains spectaculaires dans les simulations moléculaires, la modélisation physique et l’entraînement de modèles d’intelligence artificielle de grande taille.

    Cependant, plusieurs experts appellent à la prudence. Malgré ses capacités, le QLT-1 ne serait pas encore adapté aux usages quotidiens du grand public, comme le jeu vidéo ou les tâches bureautiques. « Nous sommes au début d’un nouveau cycle technologique », tempère Mendès. « L’écosystème logiciel va mettre plusieurs années à se structurer autour de ce type de matériel. »

    QuantumLeap prévoit de distribuer les premières unités aux centres de recherche dès mars 2025, avant une commercialisation plus large d’ici la fin de l’année. Estimé à environ 2 000 dollars, le prix risque de freiner une adoption immédiate — mais représente déjà une baisse considérable par rapport au coût habituel des technologies quantiques.

    Avec cette annonce, QuantumLeap se place désormais en sérieux concurrent des géants du secteur, déjà engagés dans une course mondiale autour du calcul quantique. Reste à voir si le QLT-1 tiendra les promesses spectaculaires mises en avant par la start-up. Une chose est certaine : la frontière entre science-fiction et réalité vient, une nouvelle fois, de s’amincir."""
    extract_article_info(sample_input)
