# InfraMusicStore

Projet de Bachelor – **InfraMusicStore**  
Développer une **API REST pour un disquaire en ligne**, avec une stack entièrement containerisée, inspirée du schéma de base de données **Chinook**.

Parcours : **Data / IA**

---

## 📚 Sommaire

1. [Contexte & objectifs](#contexte--objectifs)
2. [Architecture globale](#architecture-globale)
3. [Base de données relationnelle](#base-de-données-relationnelle)
4. [API REST Flask](#api-rest-flask)
5. [Conteneurisation avec Docker & Docker Compose](#conteneurisation-avec-docker--docker-compose)
6. [CI/CD avec GitHub Actions](#cicd-avec-github-actions)
7. [Documentation Swagger / OpenAPI](#documentation-swagger--openapi)
8. [Partie Data/IA – Notebook EDA](#partie-dataia--notebook-eda)
9. [Veille technologique](#veille-technologique)
10. [Évolutions possibles](#évolutions-possibles)

---

## 1. Contexte & objectifs

Le TP **InfraMusicStore** consiste à :

- Concevoir une **base de données relationnelle** pour un disquaire en ligne, structurée comme la base **Chinook** (artists, albums, tracks, genres…).
- Développer une **API REST** permettant d’exposer ces données en lecture/écriture (CRUD complet).
- Déployer l’ensemble dans un environnement **entièrement dockerisé**.
- Mettre en place un début de pipeline **CI/CD** avec GitHub Actions.
- En tant qu’étudiant **Data/IA**, réaliser une **Analyse Exploratoire des Données (EDA)** dans un notebook Jupyter à partir des données du disquaire.

---

## 2. Architecture globale

Organisation du projet :

```text
InfraMusicStore/
├─ app/
│  ├─ main.py
│  ├─ database.py
│  ├─ models.py
│  ├─ routes.py
│  ├─ requirements.txt
│  └─ Dockerfile
├─ db/
│  └─ init.sql
├─ notebooks/
│  └─ EDA_InfraMusicStore.ipynb
├─ .github/
│  └─ workflows/
│     └─ ci.yml
├─ docker-compose.yml
├─ swagger.yaml
├─ .env.example
└─ README.md
```
