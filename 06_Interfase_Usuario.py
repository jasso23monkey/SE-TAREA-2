# interfase_usuario.py

def mostrar_menu():
    print("\n" + "="*30)
    print("  SISTEMA EXPERTO - INTERFASE")
    print("="*30)
    print("1. Consultar estado del sistema")
    print("2. Ver base de conocimiento")
    print("3. Salir")
    print("="*30)

def ejecutar_interfase():
    # Base de conocimiento interna (simulada)
    conocimiento = {"bateria_baja": "Cargar por 4 horas"}
    
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            # La interfase obtiene información para el motor
            print("\n[Interfase] Solicitando datos para el motor...")
            estado = input("¿Cuál es el síntoma actual?: ").strip().lower()
            
            # Simulación de respuesta del motor de inferencia
            if estado in conocimiento:
                print(f"\n>>> CONCLUSIÓN: {conocimiento[estado]}")
            else:
                print("\n>>> El sistema no reconoce ese síntoma.")
                
        elif opcion == "2":
            # La interfase muestra información almacenada de forma clara
            print("\n--- Base de Conocimiento Actual ---")
            for falla, solucion in conocimiento.items():
                print(f"Falla: {falla} | Solución: {solucion}")
                
        elif opcion == "3":
            print("Cerrando sesión. ¡Hasta luego!")
            break
        else:
            print("Opción no válida, intente de nuevo.")

if __name__ == "__main__":
    ejecutar_interfase()