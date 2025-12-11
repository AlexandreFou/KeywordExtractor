# 🚀 Extracteur de mots-clés (NLP + Groq + Pydantic)

Ce projet permet d’extraire automatiquement **3 à 5 mots-clés pertinents** à partir d’un article en texte brut (non structuré).  
L’IA de Groq génère une proposition de mots-clés, et Pydantic vérifie que la réponse respecte le format attendu.

## ✨ Fonctionnalités
- Analyse un article en texte libre  
- Extraction automatique des mots-clés  
- Validation stricte du JSON avec Pydantic  
- Gestion des erreurs (JSON invalide, mauvaise structure…)  
- Protection de la clé API via un fichier `.env`

## 🛠️ Technologies utilisées
- **Python 3**
- **Groq API**
- **Pydantic v2**
- **python-dotenv**

## ▶️ Exécution
```bash
python main.py
