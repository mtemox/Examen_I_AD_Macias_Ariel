# Dependencias necesarias
from xmlrpc.server import SimpleXMLRPCServer

# lista de peliculas
peliculas = []

# Lógica de negocio
def crear_pelicula(nombre, genero):
    try :
        # Verifica si yá existe
        for p in peliculas:
            if (p['nombre'] == nombre) or (p['nombre'] == nombre and p['genero'] == genero):
                return 'La película ya existe'
            
        cantidad = len(peliculas)
        id = 0
        if cantidad == 0:
                id = 1
        elif cantidad > 0:
            for p in peliculas:
                if p['id'] == (cantidad + 1):
                    id = int(p['id']) + 1
                else: 
                    id = cantidad + 1

        nuevo = {
            'id': id, 'nombre': nombre, 'genero': genero
        }
        peliculas.append(nuevo)

        return f'Película agregada con éxito.'

    except ValueError:
        return 'Datos mal ingresados'
    
def actualizar_pelicula(id, nombre, genero):
    try:
        for p in peliculas:
            if p['id'] == int(id):
                p['nombre'] = str(nombre)
                p['genero'] = str(genero)
                return f'Película actualizada correctamente\nNombre: {p['nombre']}\nGénero: {p['genero']}'
        return 'No existe esa película.'
    except ValueError:
        return 'Datos mal ingresados (Solo entero).'
    

def listar_peliculas():
    if len(peliculas) == 0:
        return 'No existen películas.'
    else:
        mensaje = ""
        for p in peliculas:
            linea = '\n------------------------\n'
            mensaje += linea
            datos = f'\n[id]: {p['id']}\nNombre: {p['nombre']}\nGénero: {p['genero']}\n'
            mensaje += datos
        
        return mensaje

def eliminar_pelicula(id):
    try:
        for p in peliculas:
            if p['id'] == int(id):
                peliculas.remove(p)
                return 'Película eliminada con éxito.'
        return 'No existe esa película.'
    except ValueError:
        return 'Datos mal ingresados (Solo entero).'
    
# Creación del servidor
servidor = SimpleXMLRPCServer(('0.0.0.0', 8000), allow_none=True)
servidor.register_function(crear_pelicula, 'crear')
servidor.register_function(actualizar_pelicula, 'actualizar')
servidor.register_function(eliminar_pelicula, 'eliminar')
servidor.register_function(listar_peliculas, 'listar')

print("Servidor RPC corriendo...")
servidor.serve_forever()