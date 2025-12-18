# Definimos las clases según los objetos que devuelve la API

class UsuarioAPI:
    def __init__(self, id, name, username, email):
        self.id = id
        self.name = name
        self.username = username
        self.email = email

class Post:
    def __init__(self, userId, id, title, body):
        self.userId = userId
        self.id = id
        self.title = title
        self.body = body


class Comentario:
    def __init__(self, postId, id, name, email, body):
        self.postId = postId
        self.id = id
        self.name = name
        self.email = email
        self.body = body