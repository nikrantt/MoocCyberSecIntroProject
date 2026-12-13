import sqlite3
from cryptography.fernet import Fernet
from requests import request
from .models import Blog

# ATTENTION: This key is hardcoded for demonstration purposes only.
# In a production environment, encryption keys should be stored
# in a secure location, like environment variables
# or a dedicated secret management service.

KEY = b"pADmf39crXaXLDKqeISDSdgMG-4nnXAIYOIKOM_6YzQ="

fernet = Fernet(KEY)

def encrypt_notes(notes):
    return fernet.encrypt(notes.encode()).decode()

def decrypt_notes(notes):
    return fernet.decrypt(notes.encode()).decode()

def search_blogs(search_term):
    return Blog.objects.raw("SELECT * FROM blogs_blog WHERE is_private=FALSE AND title LIKE '%" + search_term + "%'")
    # Injection - FIX: return Blog.objects.raw("SELECT * FROM blogs_blog WHERE is_private=FALSE AND title LIKE %s", [f"%{search_term}%"])