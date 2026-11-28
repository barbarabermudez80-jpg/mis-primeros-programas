tareas = ["Aprender Python", "Subir a GitHub", "Hacer mi pagina web"]
print("Mis tareas:")
for tarea in tareas:
    print("-", tarea)

nueva = input("¿Qué tarea nueva queres agregar? ")
tareas.append(nueva)
print("Ahora tenes:")
for tarea in tareas:
    print("-", tarea)
