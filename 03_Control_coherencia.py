# control_coherencia_interactivo.py

# Base de conocimiento existente
base_conocimiento = {
    "sobrecalentamiento": "revisar ventiladores",
    "presion_alta": "abrir valvula de seguridad"
}

def subsistema_coherencia():
    print("--- SUBSISTEMA DE CONTROL DE COHERENCIA ---")
    
    # El usuario ingresa datos de forma interactiva
    condicion = input("Ingrese la falla a registrar: ").strip().lower()
    nueva_accion = input(f"Ingrese la accion para '{condicion}': ").strip().lower()

    # --- VALIDACIÓN DE COHERENCIA ---
    # El subsistema comprueba si la unidad de conocimiento es consistente [cite: 19]
    if condicion in base_conocimiento:
        accion_actual = base_conocimiento[condicion]
        
        if accion_actual != nueva_accion:
            # Informa al experto de las inconsistencias [cite: 21]
            print("\n[!] ALERTA DE INCOHERENCIA")
            print(f"Conflicto detectado: Para '{condicion}', la base ya indica '{accion_actual}'.")
            print("No se puede agregar una accion contradictoria para la misma falla.")
        else:
            print("\n[.] La informacion es coherente con la base actual.")
    else:
        # Si es coherente y nueva, se permite la entrada
        base_conocimiento[condicion] = nueva_accion
        print("\n[+] Coherencia validada. Informacion agregada exitosamente.")

if __name__ == "__main__":
    subsistema_coherencia()