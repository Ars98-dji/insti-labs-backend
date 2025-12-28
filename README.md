# 🏗️ INSTI Labs Backend API

API REST pour la gestion des laboratoires techniques de l'Institut National Supérieur de Technologie Industrielle (INSTI) de Lokossa.

## 📋 Table des Matières

- [Technologies Utilisées](#technologies-utilisées)
- [Installation](#installation)
- [Configuration](#configuration)
- [Lancement](#lancement)
- [Documentation API](#documentation-api)
- [Structure du Projet](#structure-du-projet)
- [Endpoints Disponibles](#endpoints-disponibles)

---

## 🛠️ Technologies Utilisées

- **FastAPI** 0.115.0 - Framework web moderne et rapide
- **SQLAlchemy** 2.0.36 - ORM pour Python
- **MySQL** - Base de données relationnelle
- **PyMySQL** - Connecteur MySQL pour Python
- **Pydantic** 2.10.3 - Validation des données
- **JWT** - Authentification par tokens
- **Uvicorn** - Serveur ASGI

---

## 📥 Installation

### Prérequis

- Python 3.9+
- MySQL 8.0+
- pip (gestionnaire de paquets Python)

### Étapes d'installation

1. **Cloner le repository**
```bash
git clone https://github.com/votre-username/insti-labs-backend.git
cd insti-labs-backend
```

2. **Créer un environnement virtuel**
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

3. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

4. **Créer la base de données MySQL**
```sql
CREATE DATABASE insti_labs CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

---

## ⚙️ Configuration

1. **Copier le fichier d'exemple**
```bash
cp .env.example .env
```

2. **Modifier le fichier .env**
```env
# Configuration Base de Données
DATABASE_URL=mysql+pymysql://root:votre_mot_de_passe@localhost:3306/insti_labs
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=votre_mot_de_passe
DB_NAME=insti_labs

# Sécurité JWT (GÉNÉRER UNE CLÉ UNIQUE!)
SECRET_KEY=votre_cle_secrete_unique_ici_123456789
```

**⚠️ IMPORTANT**: Générez une clé secrète sécurisée pour `SECRET_KEY`:
```bash
# Avec Python
python -c "import secrets; print(secrets.token_urlsafe(32))"

# Ou avec OpenSSL
openssl rand -hex 32
```

---

## 🚀 Lancement

### 1. Initialiser la base de données

```bash
python -m app.db.init_db
```

Cela créera:
- ✅ Toutes les tables nécessaires
- ✅ Un compte super admin par défaut: `admin@insti.bj` / `admin123`
- ✅ Les 5 départements de l'INSTI

### 2. Lancer le serveur

```bash
python run.py
```

Ou avec uvicorn directement:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Le serveur démarre sur: **http://localhost:8000**

---

## 📚 Documentation API

### Interface Swagger (Recommandée)

Accédez à la documentation interactive: **http://localhost:8000/docs**

Vous pouvez:
- ✅ Tester tous les endpoints directement
- ✅ Voir les schémas de données
- ✅ S'authentifier avec le token JWT

### Interface ReDoc (Alternative)

Documentation alternative: **http://localhost:8000/redoc**

---

## 📁 Structure du Projet

```
insti-labs-backend/
├── app/
│   ├── api/
│   │   ├── deps.py              # Dépendances (auth, DB)
│   │   └── v1/
│   │       ├── auth.py          # Authentification
│   │       ├── departments.py   # Gestion départements
│   │       └── laboratories.py  # Gestion laboratoires
│   ├── core/
│   │   ├── config.py           # Configuration globale
│   │   └── security.py         # Sécurité JWT
│   ├── db/
│   │   ├── init_db.py          # Initialisation DB
│   │   └── session.py          # Connexion DB
│   ├── models/                 # Modèles SQLAlchemy
│   │   ├── department.py
│   │   ├── laboratory.py
│   │   ├── equipment.py
│   │   ├── user.py
│   │   └── laboratory_image.py
│   ├── schemas/                # Schémas Pydantic
│   │   ├── department.py
│   │   ├── laboratory.py
│   │   └── user.py
│   └── main.py                 # Point d'entrée FastAPI
├── uploads/                    # Fichiers uploadés
├── .env                        # Variables d'environnement
├── .gitignore
├── requirements.txt
├── run.py                      # Script de lancement
└── README.md
```

---

## 🔗 Endpoints Disponibles

### Authentification (`/api/v1/auth`)

| Méthode | Endpoint | Description | Auth Required |
|---------|----------|-------------|---------------|
| POST | `/register` | Créer un compte | ❌ |
| POST | `/login` | Se connecter (obtenir token) | ❌ |
| GET | `/me` | Infos utilisateur actuel | ✅ |

### Départements (`/api/v1/departments`)

| Méthode | Endpoint | Description | Auth Required |
|---------|----------|-------------|---------------|
| GET | `/` | Liste tous les départements | ❌ |
| GET | `/{id}` | Détails d'un département | ❌ |
| POST | `/` | Créer un département | ✅ Admin |
| PUT | `/{id}` | Modifier un département | ✅ Admin |
| DELETE | `/{id}` | Supprimer un département | ✅ Admin |

### Laboratoires (`/api/v1/laboratories`)

| Méthode | Endpoint | Description | Auth Required |
|---------|----------|-------------|---------------|
| GET | `/` | Liste tous les laboratoires | ❌ |
| GET | `/?department_id={id}` | Filtrer par département | ❌ |
| GET | `/{id}` | Détails d'un laboratoire | ❌ |
| POST | `/` | Créer un laboratoire | ✅ Admin |
| PUT | `/{id}` | Modifier un laboratoire | ✅ Admin |
| DELETE | `/{id}` | Supprimer un laboratoire | ✅ Admin |

---

## 🔐 Authentification

### 1. Se connecter

```bash
curl -X POST "http://localhost:8000/api/v1/auth/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=admin@insti.bj&password=admin123"
```

Réponse:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### 2. Utiliser le token

Ajoutez le token dans le header `Authorization`:

```bash
curl -X GET "http://localhost:8000/api/v1/auth/me" \
  -H "Authorization: Bearer VOTRE_TOKEN_ICI"
```

---

## 🧪 Tester l'API

### Avec curl

```bash
# Récupérer tous les départements
curl http://localhost:8000/api/v1/departments

# Récupérer tous les laboratoires
curl http://localhost:8000/api/v1/laboratories

# Filtrer laboratoires par département
curl "http://localhost:8000/api/v1/laboratories?department_id=1"
```

### Avec la documentation Swagger

1. Allez sur http://localhost:8000/docs
2. Cliquez sur "Authorize" (cadenas en haut à droite)
3. Connectez-vous avec: `admin@insti.bj` / `admin123`
4. Testez les endpoints directement!

---

## 📦 Prochaines Étapes de Développement

- [ ] Endpoints pour les équipements (`/api/v1/equipments`)
- [ ] Endpoints pour les utilisateurs (`/api/v1/users`)
- [ ] Upload d'images de laboratoires
- [ ] Historique des modifications
- [ ] Export PDF/Excel
- [ ] Statistiques et tableau de bord
- [ ] Tests unitaires

---

## 👥 Contributeurs

- **Votre Nom** - Développeur Backend

---

## 📝 Licence

Ce projet est développé pour l'INSTI de Lokossa.

---

## 🆘 Aide et Support

En cas de problème:

1. Vérifiez que MySQL est bien démarré
2. Vérifiez vos identifiants dans le `.env`
3. Consultez les logs du serveur
4. Consultez la documentation Swagger

**Bon développement! 🚀**