# Dependencias
import xmlrpc.client

# Conectar con el servidor RPC
cliente_rpc = xmlrpc.client.ServerProxy("http://servidor_rpc:8000/")

while True:
    opcion = input("Menú, presiona\n(1). Para ver lista de películas\n(2). Para Agregar película\n(3). Para actualizar película\n(4). Para eliminar una película\n(5). Para salir :)\nEliga su opción: ")

    match float(opcion):
        case 1:
            respuesta = cliente_rpc.listar()
            print(f'\nRespuesta del servidor: \n{respuesta}\n')
        case 2:
            nombre = input('Ingrese el nombre de la película: ')
            genero = input('Ingrese el genero de la película: ')
            respuesta = cliente_rpc.crear(nombre, genero)
            print(f'\nRespuesta del servidor: \n{respuesta}\n')
        case 3:
            id = input('Ingrese el id de la película a editar: ')
            nombre = input('Ingrese el nombre de la película: ')
            genero = input('Ingrese el genero de la película: ')
            respuesta = cliente_rpc.actualizar(id, nombre, genero)
            print(f'\nRespuesta del servidor: \n{respuesta}\n')
        case 4:
            id = input('Ingrese el id de la película a ELIMINAR: ')
            respuesta = cliente_rpc.eliminar(id)
            print(f'\nRespuesta del servidor: \n{respuesta}\n')
        case 5:
            print("Nos vemos pronto.")
            print(".")
            print(".")
            print(".")
            break
        case _:
            print("Opción fuera del menú :/")

