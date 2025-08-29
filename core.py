# core.py

# Diccionario en memoria para almacenar contraseñas
# Formato: { servicio: {"username": ..., "password": ...} }
passwords = {}

def add_password(service, username, password):
    """Agrega una contraseña con usuario para un servicio"""
    passwords[service] = {"username": username, "password": password}
    return f"Contraseña guardada para {service} ({username})"

def get_password(service):
    """Obtiene la contraseña y usuario de un servicio"""
    entry = passwords.get(service)
    if entry:
        return f"Usuario: {entry['username']}, Contraseña: {entry['password']}"
    else:
        return "No existe una contraseña para ese servicio"
