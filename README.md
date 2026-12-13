# Gestion des étudiants

## Présentation

**Gestion des étudiants** est une application développée en Python permettant de gérer les informations des étudiants à l'aide d'une base de données SQLite.

L'application fonctionne à partir d'un menu interactif dans le terminal. Elle initialise automatiquement sa base de données lors du premier lancement.

## Fonctionnalités

- Ajouter un étudiant.
- Afficher la liste des étudiants.
- Modifier les informations d'un étudiant.
- Supprimer un étudiant après confirmation.
- Quitter l'application.

## Technologies utilisées

- **Python 3**
- **SQLite** : stockage des informations.
- **Jupyter Notebook** : environnement utilisé pour le développement et l'apprentissage.

## Structure du projet

```text
gestion_etudiants/
├── app.py
├── Gestion_etudiants_version_finale.ipynb
├── README.md
├── .gitignore
└── └── database/  (créé automatiquement au premier lancement)
```

## Prérequis

- Installer Python 3.
- Aucune bibliothèque externe n'est nécessaire : l'application utilise les modules intégrés à Python.

## Installation et exécution

1. Télécharger ou cloner le projet depuis GitHub.
2. Ouvrir un terminal dans le dossier du projet.
3. Exécuter la commande suivante :

```bash
python app.py
```

## Initialisation automatique de la base de données

Lors du premier lancement, l'application :

1. Crée le dossier `database` s'il n'existe pas.
2. Crée la base de données SQLite `gestion_etudiants.db`.
3. Crée la table `etudiants` si elle n'existe pas.

Aucune exécution préalable du notebook n'est nécessaire pour utiliser l'application.

Les informations ajoutées sont ensuite conservées dans la base de données locale.

## Données et sauvegardes

Les fichiers de bases de données et les sauvegardes ne sont pas publiés sur GitHub.

Chaque utilisateur dispose ainsi de sa propre base de données locale.

---

*Projet pédagogique de développement Python.*