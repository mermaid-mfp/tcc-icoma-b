import os
import requests
from dotenv import load_dotenv

load_dotenv()

FIREBASE_WEB_API_KEY = os.environ.get('FIREBASE_WEB_API_KEY')

def sign_up(email, password):
    if not FIREBASE_WEB_API_KEY:
        raise ValueError("FIREBASE_WEB_API_KEY não configurada no ambiente.")
    
    url = f"https://identitytoolkit.googleapis.com/v1/accounts:signUp?key={FIREBASE_WEB_API_KEY}"
    payload = {
        "email": email,
        "password": password,
        "returnSecureToken": True
    }
    response = requests.post(url, json=payload)
    return response.json()

def sign_in(email, password):
    if not FIREBASE_WEB_API_KEY:
        raise ValueError("FIREBASE_WEB_API_KEY não configurada no ambiente.")
        
    url = f"https://identitytoolkit.googleapis.com/v1/accounts:signInWithPassword?key={FIREBASE_WEB_API_KEY}"
    payload = {
        "email": email,
        "password": password,
        "returnSecureToken": True
    }
    response = requests.post(url, json=payload)
    return response.json()

def reset_password(email):
    if not FIREBASE_WEB_API_KEY:
        raise ValueError("FIREBASE_WEB_API_KEY não configurada no ambiente.")
        
    url = f"https://identitytoolkit.googleapis.com/v1/accounts:sendOobCode?key={FIREBASE_WEB_API_KEY}"
    payload = {
        "requestType": "PASSWORD_RESET",
        "email": email
    }
    response = requests.post(url, json=payload)
    return response.json()

def google_sign_in(id_token):
    """Valida o idToken que veio do popup do Google (Firebase Auth no front)
    e devolve os dados do usuário, ou None se o token for inválido."""
    if not FIREBASE_WEB_API_KEY:
        raise ValueError("FIREBASE_WEB_API_KEY não configurada no ambiente.")

    url = f"https://identitytoolkit.googleapis.com/v1/accounts:lookup?key={FIREBASE_WEB_API_KEY}"
    response = requests.post(url, json={"idToken": id_token})
    data = response.json()

    users = data.get("users")
    if response.status_code != 200 or not users:
        return None

    user = users[0]
    return {
        "localId": user.get("localId"),
        "email": user.get("email"),
        "displayName": user.get("displayName"),
    }