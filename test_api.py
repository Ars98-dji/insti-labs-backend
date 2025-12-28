"""
Script de test automatique pour vérifier que l'API fonctionne correctement
Lance ce script après avoir démarré le serveur avec: python test_api.py
"""

import requests
import json
from typing import Optional

BASE_URL = "http://localhost:8000"
API_URL = f"{BASE_URL}/api/v1"

class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    END = '\033[0m'

def print_success(message: str):
    print(f"{Colors.GREEN}✅ {message}{Colors.END}")

def print_error(message: str):
    print(f"{Colors.RED}❌ {message}{Colors.END}")

def print_info(message: str):
    print(f"{Colors.BLUE}ℹ️  {message}{Colors.END}")

def print_warning(message: str):
    print(f"{Colors.YELLOW}⚠️  {message}{Colors.END}")

def test_health_check():
    """Test 1: Vérifier que le serveur répond"""
    print_info("Test 1: Health Check")
    try:
        response = requests.get(f"{BASE_URL}/health", timeout=5)
        if response.status_code == 200:
            print_success("Le serveur est en ligne!")
            return True
        else:
            print_error(f"Le serveur a répondu avec le code {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print_error("Impossible de se connecter au serveur. Est-il démarré?")
        return False
    except Exception as e:
        print_error(f"Erreur: {e}")
        return False

def test_get_departments():
    """Test 2: Récupérer les départements"""
    print_info("Test 2: GET Départements")
    try:
        response = requests.get(f"{API_URL}/departments")
        if response.status_code == 200:
            departments = response.json()
            print_success(f"Récupéré {len(departments)} départements")
            for dept in departments[:2]:  # Afficher les 2 premiers
                print(f"   - {dept['name']} ({dept['code']})")
            return True
        else:
            print_error(f"Code de réponse: {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Erreur: {e}")
        return False

def test_login() -> Optional[str]:
    """Test 3: Se connecter et obtenir un token"""
    print_info("Test 3: Login")
    try:
        data = {
            "username": "admin@insti.bj",
            "password": "admin123"
        }
        response = requests.post(
            f"{API_URL}/auth/login",
            data=data  # OAuth2 utilise form data
        )
        if response.status_code == 200:
            token = response.json()["access_token"]
            print_success("Connexion réussie!")
            print(f"   Token: {token[:50]}...")
            return token
        else:
            print_error(f"Échec de connexion: {response.status_code}")
            print(f"   Réponse: {response.text}")
            return None
    except Exception as e:
        print_error(f"Erreur: {e}")
        return None

def test_get_current_user(token: str):
    """Test 4: Vérifier l'utilisateur connecté"""
    print_info("Test 4: GET Current User (authentifié)")
    try:
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.get(f"{API_URL}/auth/me", headers=headers)
        if response.status_code == 200:
            user = response.json()
            print_success(f"Utilisateur connecté: {user['full_name']}")
            print(f"   Email: {user['email']}")
            print(f"   Rôle: {user['role']}")
            return True
        else:
            print_error(f"Code de réponse: {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Erreur: {e}")
        return False

def test_get_laboratories():
    """Test 5: Récupérer les laboratoires"""
    print_info("Test 5: GET Laboratoires")
    try:
        response = requests.get(f"{API_URL}/laboratories")
        if response.status_code == 200:
            labs = response.json()
            print_success(f"Récupéré {len(labs)} laboratoires")
            if len(labs) > 0:
                lab = labs[0]
                print(f"   Exemple: {lab['name']}")
            return True
        else:
            print_error(f"Code de réponse: {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Erreur: {e}")
        return False

def test_create_laboratory(token: str):
    """Test 6: Créer un laboratoire (authentifié)"""
    print_info("Test 6: POST Nouveau Laboratoire (authentifié)")
    try:
        headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json"
        }
        data = {
            "name": "Laboratoire de Test Automatique",
            "description": "Créé par le script de test",
            "location": "Bâtiment A",
            "capacity": 20,
            "department_id": 1
        }
        response = requests.post(
            f"{API_URL}/laboratories",
            headers=headers,
            json=data
        )
        if response.status_code == 201:
            lab = response.json()
            print_success(f"Laboratoire créé avec l'ID: {lab['id']}")
            return lab['id']
        else:
            print_error(f"Échec de création: {response.status_code}")
            print(f"   Réponse: {response.text}")
            return None
    except Exception as e:
        print_error(f"Erreur: {e}")
        return None

def test_delete_laboratory(token: str, lab_id: int):
    """Test 7: Supprimer le laboratoire de test"""
    print_info(f"Test 7: DELETE Laboratoire {lab_id}")
    try:
        headers = {"Authorization": f"Bearer {token}"}
        response = requests.delete(
            f"{API_URL}/laboratories/{lab_id}",
            headers=headers
        )
        if response.status_code == 204:
            print_success("Laboratoire supprimé avec succès")
            return True
        else:
            print_error(f"Échec de suppression: {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Erreur: {e}")
        return False

def main():
    """Exécuter tous les tests"""
    print("\n" + "="*60)
    print("🧪 TESTS AUTOMATIQUES DE L'API INSTI LABS")
    print("="*60 + "\n")
    
    results = []
    
    # Test 1: Health Check
    results.append(test_health_check())
    print()
    
    if not results[0]:
        print_error("Le serveur n'est pas accessible. Arrêt des tests.")
        print_warning("Assure-toi que le serveur est démarré avec: python run.py")
        return
    
    # Test 2: Départements
    results.append(test_get_departments())
    print()
    
    # Test 3: Login
    token = test_login()
    results.append(token is not None)
    print()
    
    if not token:
        print_warning("Connexion échouée. Tests authentifiés ignorés.")
        print_warning("Vérifie que la DB est initialisée: python -m app.db.init_db")
    else:
        # Test 4: Current User
        results.append(test_get_current_user(token))
        print()
        
        # Test 5: Laboratoires
        results.append(test_get_laboratories())
        print()
        
        # Test 6: Créer un labo
        lab_id = test_create_laboratory(token)
        results.append(lab_id is not None)
        print()
        
        # Test 7: Supprimer le labo de test
        if lab_id:
            results.append(test_delete_laboratory(token, lab_id))
            print()
    
    # Résumé
    print("\n" + "="*60)
    total = len(results)
    passed = sum(results)
    print(f"📊 RÉSUMÉ: {passed}/{total} tests réussis")
    
    if passed == total:
        print_success("Tous les tests sont passés! 🎉")
    else:
        print_warning(f"{total - passed} test(s) ont échoué")
    
    print("="*60 + "\n")

if __name__ == "__main__":
    main()