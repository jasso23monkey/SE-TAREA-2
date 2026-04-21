# adquisicion_interactiva.py

# Representamos la Base de Conocimiento inicial
base_conocimiento = {
    "sobrecalentamiento": "revisar ventiladores",
    "pantalla azul": "verificar drivers de video"
}

def subsistema_adquisicion():
    print("--- SUBSISTEMA DE ADQUISICIÓN DE CONOCIMIENTO ---")
    print("Estado actual de la base:", list(base_conocimiento.keys()))
    
    # El sistema pide activamente nuevo conocimiento al usuario (experto)
    nueva_falla = input("\nExperto, ingrese una nueva falla detectada: ").strip().lower()
    nueva_solucion = input(f"¿Cual es la solución para '{nueva_falla}'?: ").strip().lower()

    # El sistema determina si el conocimiento recibido es en realidad nuevo 
    if nueva_falla in base_conocimiento:
        print(f"\n[!] Error: El conocimiento sobre '{nueva_falla}' ya existe.")
        print("No se requiere actualización en la base de datos.")
    else:
        # Si es nuevo, lo incorpora a la base de datos 
        base_conocimiento[nueva_falla] = nueva_solucion
        print(f"\n[+] Éxito: Nuevo conocimiento incorporado.")
        print(f"Regla guardada: SI {nueva_falla} ENTONCES {nueva_solucion}")

if __name__ == "__main__":
    subsistema_adquisicion()
    # Mostramos que la base ha crecido
    print("\nBase de conocimiento actualizada:", base_conocimiento)