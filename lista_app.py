tareas = []

while True:
    print("\n--- MI LISTA ---")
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
        print("Tarea agregada!")
    elif opcion == "3":
        borrar = input("¿Qué tarea queres borrar? ")
        if borrar in tareas:
            tareas.remove(borrar)
            print("Tarea borrada!")
        else:
            print("Esa tarea no esta en la lista")
    elif opcion == "4":
        print("Chau Genesis, nos vemos!")
        break
    else:
        print("Esa opcion no existe, proba de nuevo")
