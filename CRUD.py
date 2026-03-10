import os
from time import sleep

"""
CRUD
 - CREATE
 - READ
 - UPDATE
 - DELETE
"""
ANCHO = 50

dic_alumnos = {
    '45678912':{
        'nombre':'Carlos Mendoza',
        'email':'cmendoza@gmail.com'
    },
    '78912345':{
        'nombre':'Lucía Torres',
        'email':'ltorres@outlook.com'
    },
    '56789012': {
        'nombre': 'Elena Espinoza',
        'email': 'eespinoza@gmail.com'}
}

while(True):
    os.system("cls")
    print("="*ANCHO)
    print(" " * 10 + "GESTIÓN DE ALUMNOS")
    print("="*ANCHO)
    print("""
         [1] REGISTRAR ALUMNO
         [2] MOSTRAR ALUMNOS
         [3] ACTUALIZAR ALUMNO
         [4] ELIMINAR ALUMNO
         [5] SALIR
          """)
    print("=" * ANCHO)
    opcion = int(input("INGRESE OPCION : "))
    os.system("cls")
    #Registrar alumanos
    if opcion == 1:
        print("=" * ANCHO)
        print(" " * 10 + "REGISTRAR ALUMNO")
        print("=" * ANCHO)
        
        codigo = input("INGRESE DNI : ")
        nombre = input("INGRESE NOMBRE : ")
        email = input("INGRESE EMAIL : ")
        dic_nuevo_alumno = {
            'nombre':nombre,
            'email':email
        }
        dic_alumnos[codigo] = dic_nuevo_alumno
        print("Alumno registrado exitosamente.")
    
    #Mostrar alumnos
    if opcion == 2:
        print("=" * ANCHO)
        print(" " * 10 + "MOSTRAR ALUMNOS")
        print("=" * ANCHO)
        
        for codigo,info in dic_alumnos.items():
            print(f"DNI : {codigo}")
            print(f"NOMBRE : {info['nombre']}")
            print(f"EMAIL : {info['email']}")
            print("*"*ANCHO)
   
    #Actualizar alumnos
    if opcion == 3:
        print("=" * ANCHO)
        print(" " * 10 + "ACTUALIZAR ALUMNO")
        print("=" * ANCHO)
        codigo = input("Ingresar DNI del alumno: ")
        if codigo in dic_alumnos:
            print(f"Alumno encontrado: {dic_alumnos[codigo]["nombre"]}")
            print(f"Ingrese nuevos datos para el alumno o presionar Enter para mantener datos: ")
            nuevo_nombre = input(f"Ingrese nuevo nombre({dic_alumnos [codigo] ['nombre']}): ")
            nuevo_email = input(f"Ingrese nuevo email({dic_alumnos [codigo] ['email']}): ")
            if nuevo_nombre:
                dic_alumnos [codigo] ['nombre'] = nuevo_nombre
            if nuevo_email:
                dic_alumnos [codigo] ['email'] = nuevo_email
            print('Alumno actualizado ... ')
        else:
            print("Alumno no encontardo")
            
    #Eliminar Alumno
    if opcion == 4:
        print("=" * ANCHO)
        print(" " * 10 + "ELIMINAR ALUMNO")
        print("=" * ANCHO)
        codigo = input("Ingrese DNI del alumno : ")
        if codigo in dic_alumnos:
            del dic_alumnos[codigo]
            print('Alumno eliminado...')
        else:
            print("Alumno no encontrado")
    
    #Salir del sistema
    if opcion == 5:
        print("=" * ANCHO)
        print(" " * 10 + "SALIENDO DEL SISTEMA...")
        print("=" * ANCHO)
        sleep(2)
        break
    
    input("Presione ENTER para continuar...")