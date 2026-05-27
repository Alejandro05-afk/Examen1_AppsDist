from xmlrpc.server import SimpleXMLRPCServer


peliculas = [
    {"id": 1, "nombre": "Matrix", "genero": "Accion"},
    {"id": 2, "nombre": "Matrix2", "genero": "Accion"},
]

contador_id = 2


def listarPeliculas():
    return peliculas


def crearPeliculas(nombre, genero):
    global contador_id

    contador_id += 1

    nueva_pelicula = {
        "id": contador_id,
        "nombre": nombre,
        "genero": genero
    }

    peliculas.append(nueva_pelicula)

    return nueva_pelicula


def actualizarPeliculas(id, nombre, genero):

    for pelicula in peliculas:

        if pelicula["id"] == id:

            pelicula["nombre"] = nombre
            pelicula["genero"] = genero

            return True

    return False


def eliminarPelicula(id):

    for i, pelicula in enumerate(peliculas):

        if pelicula["id"] == id:

            del peliculas[i]

            return True

    return False


# Crear servidor
servidorPeliculas = SimpleXMLRPCServer(("0.0.0.0", 8000))

# Registrar funciones
servidorPeliculas.register_function(listarPeliculas, "ListarPeliculas")
servidorPeliculas.register_function(crearPeliculas, "CrearPeliculas")
servidorPeliculas.register_function(actualizarPeliculas, "ActualizarPeliculas")
servidorPeliculas.register_function(eliminarPelicula, "EliminarPelicula")

print("Escuchando peticiones en puerto 8000...")

# Mantener servidor activo
servidorPeliculas.serve_forever()