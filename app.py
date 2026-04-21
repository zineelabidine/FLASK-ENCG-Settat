# =============================================================
# app.py — Point d'entrée principal de l'application Flask
# =============================================================
# Flask est un micro-framework Python pour créer des applications web.
# "Micro" signifie qu'il est léger et minimaliste, mais extensible.

from flask import Flask, render_template, request, redirect, url_for
# Flask        : la classe principale pour créer l'application
# render_template : charge un fichier HTML depuis le dossier templates/
# request      : accède aux données envoyées par le navigateur (formulaires, URL...)
# redirect     : redirige le navigateur vers une autre URL
# url_for      : génère automatiquement l'URL d'une fonction (route)

import sqlite3
# sqlite3 est un module Python intégré (pas besoin d'installer)
# Il permet de travailler avec une base de données SQLite (un seul fichier .db)

# ------------------------------------------------------------------
# CRÉATION DE L'APPLICATION FLASK
# ------------------------------------------------------------------
app = Flask(__name__)
# __name__ indique à Flask où se trouve le projet
# Flask cherchera les templates dans le dossier "templates/"
# et les fichiers statiques (CSS, images) dans "static/"

# Nom du fichier de base de données SQLite
DATABASE = "etudiants.db"


# ------------------------------------------------------------------
# FONCTION UTILITAIRE : connexion à la base de données
# ------------------------------------------------------------------
def get_db():
    """Ouvre une connexion à la base de données SQLite."""
    conn = sqlite3.connect(DATABASE)
    # row_factory permet de récupérer les lignes comme des dictionnaires
    # ex: row["nom"] au lieu de row[0]
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Crée la table 'etudiant' si elle n'existe pas encore."""
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS etudiant (
            id      INTEGER PRIMARY KEY AUTOINCREMENT,
            nom     TEXT    NOT NULL,
            prenom  TEXT    NOT NULL,
            email   TEXT    UNIQUE NOT NULL,
            niveau  TEXT    NOT NULL
        )
    """)
    # INTEGER PRIMARY KEY AUTOINCREMENT : identifiant unique auto-incrémenté
    # TEXT NOT NULL                      : texte obligatoire
    # TEXT UNIQUE NOT NULL               : texte obligatoire et unique
    conn.commit()   # valide (sauvegarde) les modifications
    conn.close()    # ferme la connexion


# ------------------------------------------------------------------
# ROUTES — une route lie une URL à une fonction Python
# ------------------------------------------------------------------

# Route 1 : Page d'accueil — affiche la liste des étudiants
@app.route("/")
def index():
    """Récupère tous les étudiants et les affiche."""
    conn = get_db()
    etudiants = conn.execute("SELECT * FROM etudiant ORDER BY nom").fetchall()
    # fetchall() retourne toutes les lignes du résultat en liste
    conn.close()
    # render_template charge templates/index.html et lui passe la liste
    return render_template("index.html", etudiants=etudiants)


# Route 2 : Formulaire d'ajout d'un étudiant
# GET  → affiche le formulaire vide
# POST → traite les données soumises
@app.route("/ajouter", methods=["GET", "POST"])
def ajouter():
    """Ajoute un nouvel étudiant."""
    if request.method == "POST":
        # request.form contient les champs du formulaire HTML
        nom    = request.form["nom"]
        prenom = request.form["prenom"]
        email  = request.form["email"]
        niveau = request.form["niveau"]

        conn = get_db()
        conn.execute(
            "INSERT INTO etudiant (nom, prenom, email, niveau) VALUES (?, ?, ?, ?)",
            (nom, prenom, email, niveau)
            # Les "?" protègent contre les injections SQL (bonne pratique !)
        )
        conn.commit()
        conn.close()

        # Après ajout, on redirige vers la page d'accueil
        return redirect(url_for("index"))

    # Si méthode GET : on affiche juste le formulaire
    return render_template("ajouter.html")


# Route 3 : Modifier un étudiant existant
# <int:id> est un paramètre dynamique dans l'URL (ex: /modifier/3)
@app.route("/modifier/<int:id>", methods=["GET", "POST"])
def modifier(id):
    """Modifie les informations d'un étudiant."""
    conn = get_db()

    if request.method == "POST":
        nom    = request.form["nom"]
        prenom = request.form["prenom"]
        email  = request.form["email"]
        niveau = request.form["niveau"]

        conn.execute(
            "UPDATE etudiant SET nom=?, prenom=?, email=?, niveau=? WHERE id=?",
            (nom, prenom, email, niveau, id)
        )
        conn.commit()
        conn.close()
        return redirect(url_for("index"))

    # GET : on charge les données actuelles pour pré-remplir le formulaire
    etudiant = conn.execute("SELECT * FROM etudiant WHERE id=?", (id,)).fetchone()
    # fetchone() retourne une seule ligne (ou None si introuvable)
    conn.close()
    return render_template("modifier.html", etudiant=etudiant)


# Route 4 : Supprimer un étudiant
@app.route("/supprimer/<int:id>")
def supprimer(id):
    """Supprime un étudiant par son ID."""
    conn = get_db()
    conn.execute("DELETE FROM etudiant WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for("index"))


# ------------------------------------------------------------------
# LANCEMENT DE L'APPLICATION
# ------------------------------------------------------------------
if __name__ == "__main__":
    init_db()           # crée la base de données au premier lancement
    app.run(debug=True) # debug=True : recharge auto à chaque modification du code
    # ATTENTION : debug=True est uniquement pour le développement, jamais en production
