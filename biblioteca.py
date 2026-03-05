# ==========================================================
# SISTEMA DE GESTIÓN DE BIBLIOTECA DIGITAL
# ==========================================================
# Requisitos cumplidos:
# - Uso de POO (clases)
# - Uso de tuplas (titulo y autor)
# - Uso de listas (libros prestados)
# - Uso de diccionarios (libros por ISBN)
# - Uso de conjuntos (IDs únicos)
# - Métodos para todas las funcionalidades
# - Pruebas del sistema
# ==========================================================


# =========================
# CLASE LIBRO
# =========================
class Libro:
    def __init__(self, titulo, autor, categoria, isbn):
        # Tupla para datos inmutables (titulo y autor)
        self.info = (titulo, autor)
        self.categoria = categoria
        self.isbn = isbn
        self.disponible = True  # Estado del libro

    def __str__(self):
        estado = "Disponible" if self.disponible else "Prestado"
        return f"Título: {self.info[0]}, Autor: {self.info[1]}, Categoría: {self.categoria}, ISBN: {self.isbn}, Estado: {estado}"


# =========================
# CLASE USUARIO
# =========================
class Usuario:
    def __init__(self, nombre, id_usuario):
        self.nombre = nombre
        self.id_usuario = id_usuario

        # Lista para libros prestados
        self.libros_prestados = []

    def __str__(self):
        return f"Usuario: {self.nombre}, ID: {self.id_usuario}"


# =========================
# CLASE BIBLIOTECA
# =========================
class Biblioteca:
    def __init__(self):
        # Diccionario de libros (ISBN como clave)
        self.libros = {}

        # Diccionario de usuarios
        self.usuarios = {}

        # Conjunto para IDs únicos
        self.ids_usuarios = set()

    # AÑADIR LIBRO
    def añadir_libro(self, libro):
        if libro.isbn in self.libros:
            print("El libro ya existe.")
        else:
            self.libros[libro.isbn] = libro
            print("Libro añadido correctamente.")

    # QUITAR LIBRO
    def quitar_libro(self, isbn):
        if isbn in self.libros:
            if self.libros[isbn].disponible:
                del self.libros[isbn]
                print("Libro eliminado correctamente.")
            else:
                print("No se puede eliminar un libro prestado.")
        else:
            print("El libro no existe.")

    # REGISTRAR USUARIO
    def registrar_usuario(self, usuario):
        if usuario.id_usuario in self.ids_usuarios:
            print("El ID ya está registrado.")
        else:
            self.usuarios[usuario.id_usuario] = usuario
            self.ids_usuarios.add(usuario.id_usuario)
            print("Usuario registrado correctamente.")

    # ELIMINAR USUARIO
    def eliminar_usuario(self, id_usuario):
        if id_usuario in self.usuarios:
            if len(self.usuarios[id_usuario].libros_prestados) == 0:
                del self.usuarios[id_usuario]
                self.ids_usuarios.remove(id_usuario)
                print("Usuario eliminado correctamente.")
            else:
                print("El usuario tiene libros prestados.")
        else:
            print("Usuario no encontrado.")

    # PRESTAR LIBRO
    def prestar_libro(self, isbn, id_usuario):
        if isbn in self.libros and id_usuario in self.usuarios:
            libro = self.libros[isbn]
            usuario = self.usuarios[id_usuario]

            if libro.disponible:
                libro.disponible = False
                usuario.libros_prestados.append(libro)
                print("Libro prestado correctamente.")
            else:
                print("El libro no está disponible.")
        else:
            print("Libro o usuario no encontrado.")

    # DEVOLVER LIBRO
    def devolver_libro(self, isbn, id_usuario):
        if id_usuario in self.usuarios:
            usuario = self.usuarios[id_usuario]

            for libro in usuario.libros_prestados:
                if libro.isbn == isbn:
                    libro.disponible = True
                    usuario.libros_prestados.remove(libro)
                    print("Libro devuelto correctamente.")
                    return

            print("El usuario no tiene ese libro.")
        else:
            print("Usuario no encontrado.")

    # BUSCAR LIBROS
    def buscar_libros(self, criterio, valor):
        resultados = []

        for libro in self.libros.values():
            if criterio == "titulo" and libro.info[0] == valor:
                resultados.append(libro)
            elif criterio == "autor" and libro.info[1] == valor:
                resultados.append(libro)
            elif criterio == "categoria" and libro.categoria == valor:
                resultados.append(libro)

        return resultados

    # LISTAR LIBROS PRESTADOS
    def listar_libros_prestados(self, id_usuario):
        if id_usuario in self.usuarios:
            return self.usuarios[id_usuario].libros_prestados
        else:
            print("Usuario no encontrado.")
            return []


# =========================
# PRUEBAS DEL SISTEMA
# =========================
print("\n--- PRUEBAS DEL SISTEMA ---\n")

biblioteca = Biblioteca()

# Crear libros
libro1 = Libro("1984", "George Orwell", "Ficción", "111")
libro2 = Libro("El Principito", "Antoine de Saint-Exupéry", "Infantil", "222")
libro3 = Libro("Python Básico", "Juan Pérez", "Educativo", "333")

# Añadir libros
biblioteca.añadir_libro(libro1)
biblioteca.añadir_libro(libro2)
biblioteca.añadir_libro(libro3)

# Registrar usuarios
usuario1 = Usuario("Melina", "U001")
usuario2 = Usuario("Carlos", "U002")

biblioteca.registrar_usuario(usuario1)
biblioteca.registrar_usuario(usuario2)

# Prestar libro
biblioteca.prestar_libro("111", "U001")

# Listar libros prestados
print("\nLibros prestados a Melina:")
for libro in biblioteca.listar_libros_prestados("U001"):
    print(libro)

# Devolver libro
biblioteca.devolver_libro("111", "U001")

# Buscar por categoría
print("\nLibros categoría Infantil:")
for libro in biblioteca.buscar_libros("categoria", "Infantil"):
    print(libro)

print("\n--- FIN ---")