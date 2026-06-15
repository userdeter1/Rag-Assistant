<div align="center">

# 🤖 RAG Chatbot

**Un Assistant IA intelligent capable de lire, comprendre et discuter de vos documents PDF.**

[![Next.js](https://img.shields.io/badge/Next.js-14-black?style=for-the-badge&logo=next.js)](https://nextjs.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-009688?style=for-the-badge&logo=fastapi)](https://fastapi.tiangolo.com/)
[![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python)](https://www.python.org/)
[![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?style=for-the-badge&logo=docker)](https://www.docker.com/)

[Fonctionnalités](#-fonctionnalités) • [Architecture](#-architecture) • [Prérequis](#-prérequis) • [Installation](#-installation) • [Utilisation](#-utilisation)

</div>

---

## 🌟 Fonctionnalités

* 📄 **Indexation de Documents (PDF)** : Glissez et déposez simplement vos fichiers PDF pour les ajouter à la base de connaissances de l'IA.
* ⚡ **Traitement Local des Vecteurs** : Génération d'embeddings locaux et ultra-rapides grâce à **FastEmbed** (`BAAI/bge-small-en-v1.5`), garantissant une confidentialité maximale sur l'extraction des données.
* 🧠 **Génération Augmentée (RAG)** : Utilise l'API **Groq** (modèle `Llama-3.3-70b-versatile`) pour une génération de texte extrêmement rapide et précise basée exclusivement sur les documents fournis.
* 🗄️ **Stockage Vectoriel Robuste** : Utilisation de **ChromaDB** pour le stockage persistant et la recherche des embeddings.
* 💻 **Interface Utilisateur Moderne** : Une UI élégante, sombre et minimaliste développée avec **Next.js** et **Tailwind CSS**.
* 🐳 **Déploiement Simplifié** : Environnement entièrement conteneurisé avec **Docker Compose**.

## 🏗️ Architecture

Le projet est divisé en deux parties principales :

1. **Frontend (`/frontend`)** :
   - Application React propulsée par Next.js (App Router).
   - Tailwind CSS pour le style et l'UI.
   - Gère le chat en temps réel et l'upload de fichiers via une interface intuitive.

2. **Backend (`/backend`)** :
   - Serveur FastAPI hautes performances.
   - **Agno Framework** pour orchestrer le RAG (Agents, Chunks, Embeddings).
   - **ChromaDB** pour stocker de façon persistante la base de données vectorielle.

## 📋 Prérequis

Avant de commencer, assurez-vous d'avoir installé :
- [Docker](https://docs.docker.com/get-docker/)
- [Docker Compose](https://docs.docker.com/compose/install/)
- Une clé API [Groq](https://console.groq.com/) valide.

## 🚀 Installation

### 1. Cloner le dépôt
```bash
git clone https://github.com/userdeter1/Rag-Assistant.git
cd rag-chatbot
```

### 2. Configurer les variables d'environnement

Le projet requiert deux fichiers `.env.local`. Des fichiers d'exemples sont fournis.

**Pour le Backend :**
Créez un fichier `backend/.env.local` et ajoutez-y votre clé API :
```env
GROQ_API_KEY=votre_cle_api_groq_ici
INDEX_CHUNK_SIZE=500
INDEX_CHUNK_OVERLAP=50
CHROMA_PATH=/app/chroma_data
CHROMA_COLLECTION=documents
CHAT_RETRIEVAL_TOP_K=4
```

**Pour le Frontend :**
Créez un fichier `frontend/.env.local` :
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

### 3. Lancer l'application

Démarrez les conteneurs avec Docker Compose à la racine du projet :
```bash
docker-compose up --build -d
```
*Le flag `--build` assure que l'image Python est correctement construite avec toutes les dépendances locales (notamment FastEmbed).*

L'application sera alors accessible :
- **Frontend** : [http://localhost:3000](http://localhost:3000)
- **Backend API Docs** : [http://localhost:8000/docs](http://localhost:8000/docs)

## 💡 Utilisation

1. Accédez à l'interface via votre navigateur à `http://localhost:3000`.
2. Cliquez sur le bouton **"Index Documents"** en haut à droite.
3. Importez un document PDF (ex: un contrat, un manuel, un article).
4. Attendez la confirmation du succès de l'indexation.
5. Utilisez la barre de chat pour poser des questions ! L'assistant basera ses réponses **strictement** sur le document que vous venez de lui fournir.

---
<div align="center">
  <i>Développé avec passion pour simplifier l'interaction avec les documents complexes.</i>
</div>
