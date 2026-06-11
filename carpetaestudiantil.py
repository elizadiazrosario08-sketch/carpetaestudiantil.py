carreras: tuple[str, ...] = ("Ingenieria de Software", "Contabilidad", "Derecho")


personas: list[tuple[str, str, int, int]] = [
  # Nombre, apellido, edad, carrera
]
  
estudiantes:list[dict[str, str | int]] = [
  # Lista de diccionario con nombre, apellido, edad, carrera
]

for _ in range(5) :
    nombre = input("Nombre: ")
    apellido = input("Apellido: ")
    edad = int(input("Edad: "))
    carrera = int(input("Carrera ( 0=Software, 1=Contabilidad, 2=Derecho): "))

#crear  tuplas y agregar personas a la lista
    tupla_persona = ( nombre, apellido, edad, carrera)
    personas.append(tupla_persona)

    # Recorrer la lista para crear el diccionario
    for persona in personas:
        diccionario_estudiante = {
        "nombre" : persona[0],
        "apellido" :persona[1],
        "edad" : persona[2],
        "carrera" : carreras[persona[3]]
        }
        estudiantes.append(diccionario_estudiante)

    for  estudiante in estudiantes:
       print(
            f"{estudiante['nombre']} {estudiante['apellido']} "
            f"tiene {estudiante['edad']} años y estudia "
            f"{estudiante['carrera']}"
       )
        