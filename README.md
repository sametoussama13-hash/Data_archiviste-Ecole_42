## Description 📖

Ce projet a pour objectif de maîtriser les fondamentaux de la manipulation de fichiers en Python 3.10+ à travers cinq exercices progressifs :

    Lecture de fichiers

    Écriture de fichiers

    Gestion des flux (stdin, stdout, stderr)

    Utilisation du with (context manager)

    Gestion des erreurs (try/except)

Chaque exercice simule une mission d’archiviste chargé de préserver les données numériques.

## Prérequis 🛠️

- Python 3.10+

- Respect des normes flake8

- Type hints obligatoires

- Utilisation stricte des fonctions autorisées par exercice

📂 Structure du projet
.
├── ex0/
│   └── ft_ancient_text.py
├── ex1/
│   └── ft_archive_creation.py
├── ex2/
│   └── ft_stream_management.py
├── ex3/
│   └── ft_vault_security.py
├── ex4/
│   └── ft_crisis_response.py
└── README.md
## Exercices 📜

### Exercise 0 – Ancient Text Recovery 🔎

📁 ex0/ft_ancient_text.py
🧰 Fonctions autorisées : open(), read(), close(), print()

#### Objectif

- Lire le fichier ancient_fragment.txt

- Afficher son contenu formaté

- Gérer le cas où le fichier est absent

- Compétences

- Mode lecture 'r'

- Gestion simple d’erreur

- Fermeture correcte des fichiers

### Exercise 1 – Archive Creation 🏗️

📁 ex1/ft_archive_creation.py
🧰 Fonctions autorisées : open(), write(), close(), print()

#### Objectif

- Créer new_discovery.txt

- Écrire trois entrées formatées

- Afficher les messages système

- Compétences

- Mode écriture 'w'

- Différence entre lecture (r) et écriture (w)

- Risque d’écrasement des données

### Exercise 2 – Stream Management 📡

📁 ex2/ft_stream_management.py
🧰 Modules autorisés : sys, stdin, stdout, stderr

#### Objectif

- Récupérer des entrées utilisateur

- Envoyer :

    messages standards → stdout

    alertes → stderr

    Compétences

    Séparation des flux

    Communication terminal propre

### Exercise 3 – Vault Security 🔐

📁 ex3/ft_vault_security.py
🧰 Fonctions autorisées : open(), read(), write(), print()
⚠️ Utilisation obligatoire de with

#### Objectif

- Lire et écrire de manière sécurisée

- Garantir la fermeture automatique des fichiers

- Compétences

- Context manager

- Sécurité des ressources

- Principe RAII

### Exercise 4 – Crisis Response 🚨

📁 ex4/ft_crisis_response.py
🧰 Fonctions autorisées : open(), read(), write(), print()
⚠️ Utilisation obligatoire de with et try/except

#### Objectif

- Gérer :

    - FileNotFoundError

    - PermissionError

    - Autres exceptions

    - Cas de succès

    - Compétences

    - Gestion robuste des erreurs

    - Stabilité système

    - Prévention de la corruption des données

## Lancer les exercices 🚀
python3 ex0/ft_ancient_text.py
python3 ex1/ft_archive_creation.py
python3 ex2/ft_stream_management.py
python3 ex3/ft_vault_security.py
python3 ex4/ft_crisis_response.py

## Concepts Clés 🧠
Concept	Importance
open()	Accès aux fichiers
with	Fermeture automatique sécurisée
Streams	Séparation des canaux
try/except	Gestion des erreurs
Mode r / w	Protection des données
## Bonnes Pratiques 🛡️

Toujours fermer les fichiers

Ne jamais mélanger stdout et stderr

Gérer proprement les exceptions

Écrire un code clair et compréhensible

Comprendre chaque ligne produite

## Auteur ✨

Projet réalisé dans le cadre du cursus 42 – Data Archivist.