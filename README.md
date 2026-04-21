# Projet Flask + SQLite — Introduction au développement web
### Cours ENCG Settat — Systèmes d'Information & Bases de Données

Application web simple de **gestion des étudiants** construite avec Flask (Python) et SQLite.

---

## Démarrage rapide — Guide étudiant

Suivez ces étapes **dans l'ordre** pour lancer le projet sur votre machine.

### Étape 1 — Vérifier que Python est installé

Ouvrez un terminal (cmd ou PowerShell sous Windows) et tapez :

```bash
python --version
```

Vous devez voir quelque chose comme `Python 3.10.x` ou supérieur.  
Si Python n'est pas installé, téléchargez-le sur [python.org](https://www.python.org/downloads/) et cochez **"Add Python to PATH"** lors de l'installation.

---

### Étape 2 — Vérifier que Git est installé

```bash
git --version
```

Si Git n'est pas installé, téléchargez-le sur [git-scm.com](https://git-scm.com/downloads).

---

### Étape 3 — Cloner le projet

```bash
git clone https://github.com/zineelabidine/FLASK-ENCG-Settat.git
```

Cela crée un dossier `FLASK-ENCG-Settat/` dans votre répertoire courant.

---

### Étape 4 — Aller dans le dossier du projet

```bash
cd FLASK-ENCG-Settat
```

---

### Étape 5 — Créer un environnement virtuel (recommandé)

Un environnement virtuel isole les dépendances du projet de votre Python global.

```bash
# Créer l'environnement
python -m venv venv

# L'activer (Windows)
venv\Scripts\activate

# L'activer (Mac / Linux)
source venv/bin/activate
```

Vous devriez voir `(venv)` apparaître au début de votre ligne de commande.

---

### Étape 6 — Installer les dépendances

```bash
pip install -r requirements.txt
```

Cela installe Flask (la seule dépendance externe du projet).

---

### Étape 7 — Lancer l'application

```bash
python app.py
```

Vous devriez voir :

```
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

---

### Étape 8 — Ouvrir dans le navigateur

Ouvrez votre navigateur et allez sur :

```
http://127.0.0.1:5000
```

L'application est en ligne ! La base de données `etudiants.db` est créée **automatiquement** au premier lancement.

---

### Pour arrêter l'application

Dans le terminal, appuyez sur `Ctrl + C`.

---

## Structure du projet

```
FLASK-ENCG-Settat/
│
├── app.py               ← Application principale (routes, logique)
├── requirements.txt     ← Dépendances Python à installer
│
├── templates/           ← Pages HTML (moteur de templates Jinja2)
│   ├── base.html        ← Squelette commun (navbar, footer)
│   ├── index.html       ← Liste des étudiants
│   ├── ajouter.html     ← Formulaire d'ajout
│   └── modifier.html    ← Formulaire de modification
│
└── static/              ← Fichiers statiques (CSS, images, JS)
    └── style.css        ← Feuille de style de l'application
```

---

## Fonctionnalités (CRUD)

| Opération | URL | Méthode HTTP |
|---|---|---|
| **C**reate — Ajouter | `/ajouter` | GET + POST |
| **R**ead — Lister | `/` | GET |
| **U**pdate — Modifier | `/modifier/<id>` | GET + POST |
| **D**elete — Supprimer | `/supprimer/<id>` | GET |

---

## Concepts clés abordés

### Flask
- **Route** : lien entre une URL et une fonction Python (`@app.route`)
- **Template** : fichier HTML avec du code Jinja2 (`{{ variable }}`, `{% for %}`)
- **Héritage de templates** : `base.html` définit le squelette, les autres pages l'étendent
- **request** : accéder aux données d'un formulaire (`request.form["champ"]`)
- **redirect / url_for** : rediriger après une action (pattern POST-Redirect-GET)

### SQLite
- Base de données **stockée dans un seul fichier** (`.db`) — parfaite pour apprendre
- Module **sqlite3** intégré à Python, aucune installation nécessaire
- Requêtes SQL de base : `CREATE TABLE`, `SELECT`, `INSERT`, `UPDATE`, `DELETE`
- **Paramètres `?`** : protection contre les injections SQL

---

## Schéma de la base de données

```sql
CREATE TABLE etudiant (
    id      INTEGER PRIMARY KEY AUTOINCREMENT,
    nom     TEXT    NOT NULL,
    prenom  TEXT    NOT NULL,
    email   TEXT    UNIQUE NOT NULL,
    niveau  TEXT    NOT NULL
);
```

---

## Cycle de vie d'une requête Flask

```
Navigateur  →  URL (/ajouter)
               ↓
Flask       →  trouve la route @app.route("/ajouter")
               ↓
Python      →  exécute la fonction ajouter()
               ↓
SQLite      →  INSERT INTO etudiant ...
               ↓
Flask       →  redirect vers /
               ↓
Navigateur  ←  affiche la liste mise à jour
```

---

*Cours Introduction Flask — ENCG Settat*
