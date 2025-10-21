#!/usr/bin/env python3
"""
Aplicación de gestión de tareas - v1.1.0
"""

tareas = []

def listar_tareas():
    if not tareas:
        print("No hay tareas pendientes")
    else:
        for i, tarea in enumerate(tareas, 1):
            print(f"{i}. {tarea}")

def añadir_tarea():
    tarea = input("Introduce la tarea: ")
    tareas.append(tarea)
    print(f"✓ Tarea añadida: {tarea}")

def main():
    while True:
        print("\n=== Gestor de Tareas v1.1.0 ===")
        print("1. Listar tareas")
        print("2. Añadir tarea")
        print("3. Salir")
        
        opcion = input("\nElige una opción: ")
        
        if opcion == "1":
            listar_tareas()
        elif opcion == "2":
            añadir_tarea()
        elif opcion == "3":
            print("¡Hasta pronto!")
            break
        else:
            print("Opción no válida")

if __name__ == "__main__":
    main()
