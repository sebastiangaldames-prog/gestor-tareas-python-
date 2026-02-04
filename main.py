def cargar_tareas():
    try:
        with open("tasks.txt", "r") as archivo:
            return [linea.strip() for linea in archivo.readlines()]
    except FileNotFoundError:
        return []

def guardar_tareas(tareas):
    with open("tasks.txt", "w") as archivo:
        for tarea in tareas:
            archivo.write(tarea + "\n")

def mostrar_tareas(tareas):
    if not tareas:
        print("No hay tareas pendientes.")
        return
    for i, tarea in enumerate(tareas, 1):
        print(f"{i}. {tarea}")

def agregar_tarea(tareas):
    tarea = input("Nueva tarea: ")
    tareas.append(tarea)
    guardar_tareas(tareas)

def eliminar_tarea(tareas):
    mostrar_tareas(tareas)
    num = int(input("Número de tarea a eliminar: "))
    tareas.pop(num - 1)
    guardar_tareas(tareas)

def menu():
    tareas = cargar_tareas()
    while True:
        print("\n1. Ver tareas")
        print("2. Agregar tarea")
        print("3. Eliminar tarea")
        print("4. Salir")

        opcion = input("Opción: ")

        if opcion == "1":
            mostrar_tareas(tareas)
        elif opcion == "2":
            agregar_tarea(tareas)
        elif opcion == "3":
            eliminar_tarea(tareas)
        elif opcion == "4":
            break
        else:
            print("Opción inválida")

menu()
