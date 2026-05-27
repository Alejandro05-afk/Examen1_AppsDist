import xmlrpc.client

# Conexión al servidor
clientePeliculas = xmlrpc.client.ServerProxy("http://servidor:8000")

while True:

    print("\n----- MENU -----")
    print("1. Ver lista de películas")
    print("2. Agregar película")
    print("3. Actualizar película")
    print("4. Eliminar película")
    print("5. Salir")

    opcion = input("Seleccione una opción: ")

    # SALIR
    if opcion == "5":
        print("Saliendo del sistema...")
        break

    # LISTAR
    elif opcion == "1":

        peliculas = clientePeliculas.ListarPeliculas()

        print("\nLISTA DE PELÍCULAS")

        for pelicula in peliculas:

            print(
                f"ID: {pelicula['id']} | "
                f"Nombre: {pelicula['nombre']} | "
                f"Género: {pelicula['genero']}"
            )

    # CREAR
    elif opcion == "2":

        nombre = input("Ingrese el nombre de la película: ")
        genero = input("Ingrese el género de la película: ")

        pelicula = clientePeliculas.CrearPeliculas(nombre, genero)

        print("Película agregada correctamente")
        print(pelicula)

    # ACTUALIZAR
    elif opcion == "3":

        id_pelicula = int(input("Ingrese el ID de la película: "))

        nombre = input("Ingrese el nuevo nombre: ")
        genero = input("Ingrese el nuevo género: ")

        actualizado = clientePeliculas.ActualizarPeliculas(
            id_pelicula,
            nombre,
            genero
        )

        if actualizado:
            print("Película actualizada correctamente")
        else:
            print("No se encontró la película")

    # ELIMINAR
    elif opcion == "4":

        id_pelicula = int(input("Ingrese el ID de la película: "))

        eliminado = clientePeliculas.EliminarPelicula(id_pelicula)

        if eliminado:
            print("Película eliminada correctamente")
        else:
            print("No se encontró la película")

    # OPCIÓN INVÁLIDA
    else:
        print("Opción no válida, intente nuevamente")