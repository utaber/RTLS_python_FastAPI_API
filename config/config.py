import firebase_admin as firebase
from firebase_admin import credentials, firestore

cred = credentials.Certificate("simple-app_firebase-token.json")
firebase.initialize_app(cred)

db = firestore.client()

def db_connect():
    return db