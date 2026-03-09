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
        
        dni = input("Ingrese el DNI del alumno a actualizar/modificar: ")
        if dni in dic_alumnos:
            print(f"Datos Actuales del alumno \nNombre: {dic_alumnos[dni]["nombre"]} \nEmail: {dic_alumnos[dni]["email"]}")
            
            actualizar_nombre = input("Ingrese nuevo nombre o presione Enter para mantener actual: ")
            actualizar_email = input("Ingrese nuevo email o presione Enter para mantener: ")
            
            if actualizar_nombre:
                dic_alumnos[dni]["nombre"] = actualizar_nombre
            if actualizar_email:
                dic_alumnos[dni]['email'] = actualizar_email  
            print("Datos actualizados de manera satisfactoria!!!")
        else:
            print("El DNI ingresado no existe dentro del sistema")
    
    #Eliminar Alumno
    if opcion == 4:
        print("=" * ANCHO)
        print(" " * 10 + "ELIMINAR ALUMNO")
        print("=" * ANCHO)
        
        dni = input("Ingrese el DNI del alumno a eliminar: ")
        if dni in dic_alumnos:
            eliminar = dic_alumnos.pop(dni)
            print(f"Se Eliminó de manear satisfactoria al alumno/a {eliminar["nombre"]}")
        else:
            print("El DNI ingresado no existe dentro del sistema")
    
    #Salir del sistema
    if opcion == 5:
        print("=" * ANCHO)
        print(" " * 10 + "SALIENDO DEL SISTEMA...")
        print("=" * ANCHO)
        sleep(2)
        break
    
    input("Presione ENTER para continuar...")