import bcrypt

def encriptar_pass(password):
    """Recibe texto plano, devuelve hash encriptado"""
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
    return hashed

def validar_pass(password_plana, password_hashed):
    """Compara la contraseña ingresada con el hash guardado"""
    return bcrypt.checkpw(password_plana.encode('utf-8'), password_hashed)