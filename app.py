
import os
import sqlite3


# ==================================================
# 1. CONFIGURATION DU PROJET ET DE LA BASE DE DONNEES
# ==================================================

DOSSIER_PROJET = os.path.dirname(os.path.abspath(__file__))

CHEMIN_DATABASE = os.path.join(
    DOSSIER_PROJET,
    "database",
    "gestion_etudiants.db"
)



def obtenir_connexion():
    """Créer ou ouvrir la base de données du projet."""

    try:
        # Créer le dossier database s'il n'existe pas
        os.makedirs(os.path.dirname(CHEMIN_DATABASE), exist_ok=True)

        # Ouvrir la base (SQLite la crée si elle est absente)
        connexion = sqlite3.connect(CHEMIN_DATABASE)

        # Créer la table si elle n'existe pas
        curseur = connexion.cursor()

        curseur.execute("""
            CREATE TABLE IF NOT EXISTS etudiants (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                numero TEXT UNIQUE NOT NULL,
                nom TEXT NOT NULL,
                prenom TEXT,
                filiere TEXT NOT NULL
            )
        """)

        connexion.commit()

        return connexion

    except sqlite3.Error as erreur:
        print("\nErreur de base de données :", erreur)

        if 'connexion' in locals():
            connexion.close()

        return None

    except OSError as erreur:
        print("\nErreur de création du dossier :", erreur)
        return None



# ==================================================
# 2. AJOUTER UN ETUDIANT
# ==================================================

def ajouter_etudiant():

    print("\n--- AJOUTER UN ETUDIANT ---")

    numero = input("Numéro de l'étudiant : ").strip()
    nom = input("Nom : ").strip()
    prenom = input("Prénom : ").strip()
    filiere = input("Filière : ").strip()

    if not all([numero, nom, prenom, filiere]):
        print("\nErreur : tous les champs doivent être renseignés.")
        return

    connexion = obtenir_connexion()

    if connexion is None:
        return

    try:
        curseur = connexion.cursor()

        curseur.execute("""
            INSERT INTO etudiants (numero, nom, prenom, filiere)
            VALUES (?, ?, ?, ?)
        """, (numero, nom, prenom, filiere))

        connexion.commit()

        print("\nÉtudiant ajouté avec succès.")

    except sqlite3.IntegrityError:
        print("\nErreur : ce numéro d'étudiant existe déjà.")

    except sqlite3.Error as erreur:
        print("\nErreur lors de l'ajout :", erreur)

    finally:
        connexion.close()


# ==================================================
# 3. AFFICHER LES ETUDIANTS
# ==================================================

def afficher_etudiants():

    print("\n--- LISTE DES ETUDIANTS ---")

    connexion = obtenir_connexion()

    if connexion is None:
        return

    try:
        curseur = connexion.cursor()

        curseur.execute("""
            SELECT id, numero, nom, prenom, filiere
            FROM etudiants
            ORDER BY id
        """)

        etudiants = curseur.fetchall()

        if not etudiants:
            print("\nAucun étudiant enregistré.")
            return

        for etudiant in etudiants:
            print("\n--------------------------------")
            print("ID       :", etudiant[0])
            print("Numéro   :", etudiant[1])
            print("Nom      :", etudiant[2])
            print("Prénom   :", etudiant[3])
            print("Filière  :", etudiant[4])

        print("\n--------------------------------")
        print("Nombre total d'étudiants :", len(etudiants))

    except sqlite3.Error as erreur:
        print("\nErreur lors de l'affichage :", erreur)

    finally:
        connexion.close()


# ==================================================
# 4. MODIFIER UN ETUDIANT
# ==================================================

def modifier_etudiant():

    print("\n--- MODIFIER UN ETUDIANT ---")

    numero = input("Numéro de l'étudiant à modifier : ").strip()

    if not numero:
        print("\nErreur : le numéro est obligatoire.")
        return

    connexion = obtenir_connexion()

    if connexion is None:
        return

    try:
        curseur = connexion.cursor()

        curseur.execute("""
            SELECT numero, nom, prenom, filiere
            FROM etudiants
            WHERE numero = ?
        """, (numero,))

        etudiant = curseur.fetchone()

        if etudiant is None:
            print("\nAucun étudiant trouvé avec ce numéro.")
            return

        print("\nInformations actuelles :")
        print("Numéro  :", etudiant[0])
        print("Nom     :", etudiant[1])
        print("Prénom  :", etudiant[2])
        print("Filière :", etudiant[3])

        print("\nSaisissez les nouvelles informations :")

        nouveau_numero = input("Nouveau numéro : ").strip()
        nouveau_nom = input("Nouveau nom : ").strip()
        nouveau_prenom = input("Nouveau prénom : ").strip()
        nouvelle_filiere = input("Nouvelle filière : ").strip()

        if not all([
            nouveau_numero,
            nouveau_nom,
            nouveau_prenom,
            nouvelle_filiere
        ]):
            print("\nErreur : tous les champs doivent être renseignés.")
            return

        curseur.execute("""
            UPDATE etudiants
            SET numero = ?, nom = ?, prenom = ?, filiere = ?
            WHERE numero = ?
        """, (
            nouveau_numero,
            nouveau_nom,
            nouveau_prenom,
            nouvelle_filiere,
            numero
        ))

        connexion.commit()

        print("\nÉtudiant modifié avec succès.")

    except sqlite3.IntegrityError:
        print("\nErreur : ce numéro d'étudiant existe déjà.")

    except sqlite3.Error as erreur:
        print("\nErreur lors de la modification :", erreur)

    finally:
        connexion.close()


# ==================================================
# 5. SUPPRIMER UN ETUDIANT
# ==================================================

def supprimer_etudiant():

    print("\n--- SUPPRIMER UN ETUDIANT ---")

    numero = input("Numéro de l'étudiant à supprimer : ").strip()

    if not numero:
        print("\nErreur : le numéro est obligatoire.")
        return

    connexion = obtenir_connexion()

    if connexion is None:
        return

    try:
        curseur = connexion.cursor()

        curseur.execute("""
            SELECT numero, nom, prenom, filiere
            FROM etudiants
            WHERE numero = ?
        """, (numero,))

        etudiant = curseur.fetchone()

        if etudiant is None:
            print("\nAucun étudiant trouvé avec ce numéro.")
            return

        print("\nÉtudiant concerné :")
        print("Numéro  :", etudiant[0])
        print("Nom     :", etudiant[1])
        print("Prénom  :", etudiant[2])
        print("Filière :", etudiant[3])

        confirmation = input(
            "\nConfirmez-vous la suppression ? (oui/non) : "
        ).strip().lower()

        if confirmation != "oui":
            print("\nSuppression annulée.")
            return

        curseur.execute("""
            DELETE FROM etudiants
            WHERE numero = ?
        """, (numero,))

        connexion.commit()

        print("\nÉtudiant supprimé avec succès.")

    except sqlite3.Error as erreur:
        print("\nErreur lors de la suppression :", erreur)

    finally:
        connexion.close()


# ==================================================
# 6. MENU PRINCIPAL
# ==================================================

def menu_principal():

    while True:

        print("\n====================================")
        print("       GESTION DES ETUDIANTS")
        print("====================================")

        print("1. Ajouter un étudiant")
        print("2. Afficher les étudiants")
        print("3. Modifier un étudiant")
        print("4. Supprimer un étudiant")
        print("5. Quitter")

        choix = input("\nVotre choix (1 à 5) : ").strip()

        if choix == "1":
            ajouter_etudiant()

        elif choix == "2":
            afficher_etudiants()

        elif choix == "3":
            modifier_etudiant()

        elif choix == "4":
            supprimer_etudiant()

        elif choix == "5":
            print("\nMerci d'avoir utilisé notre application.")
            break

        else:
            print("\nChoix invalide. Veuillez choisir entre 1 et 5.")


# ==================================================
# 7. POINT DE DEMARRAGE DE L'APPLICATION
# ==================================================

if __name__ == "__main__":
    menu_principal()
