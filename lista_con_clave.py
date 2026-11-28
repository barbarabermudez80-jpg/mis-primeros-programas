clave_correcta = "genesis123"
clave = input("Escribi tu contraseña: ")
if clave != clave_correcta:
    print("Contraseña incorrecta, chau!")
    exit()

print("Bienvenida 【entity-Genesis¦canonical_name=Genesis】, entraste!")

tareas = []
try:
    archivo = open("tareas.txt", "r")
    for linea in archivo:
        tareas.append(linea.strip())
    archivo.close()
    print("Cargue tus tareas guardadas")
except:
    print("No habia tareas guardadas, empezamos de cero")

while True:
    print("\n--- MI LISTA CON CLAVE ---")
    print("1. Ver tareas")
    print("2. Agregar tarea")
    print("3. Borrar tarea")
    print("4. Salir")
    opcion = input("Elegi una opcion: ")

    if opcion == "1":
        if len(tareas) == 0:
            print("No tenes tareas todavia")
        else:
            for tarea in tareas:
                print("-", tarea)
    elif opcion == "2":
        nueva = input("¿Qué tarea queres agregar? ")
        tareas.append(nueva)
        archivo = open("tareas.txt", "a")
        archivo.write(nueva + "\n")
        archivo.close()
        print("Tarea agregada y guardada!")
    elif opcion == "3":
        borrar = input("¿Qué tarea queres borrar? ")
        if borrar in tareas:
            tareas.remove(borrar)
            archivo = open("tareas.txt", "w")
            for tarea in tareas:
                archivo.write(tarea + "\n")
            archivo.close()
            print("Tarea borrada y guardada!")
        else:
            print("Esa tarea no esta en la lista")
    elif opcion == "4":
        print("Chau Genesis, tus tareas quedaron guardadas!")
        break
    else:
        print("Esa opcion no existe, proba de nuevo")
