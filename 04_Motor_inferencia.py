# motor_inferencia.py

# --- BASE DE CONOCIMIENTO (Reglas permanentes) ---
base_conocimiento = {
    "lluvia": "llevar paraguas",
    "frio": "usar abrigo",
    "sol": "usar protector solar"
}

# --- MOTOR DE INFERENCIA ---
def motor_inferencia(datos_usuario):
    """
    Analiza los datos a la luz del conocimiento para sacar conclusiones.
    """
    conclusiones = []
    
    # El motor aplica el conocimiento a los datos 
    for sintoma in datos_usuario:
        if sintoma in base_conocimiento:
            conclusion = base_conocimiento[sintoma]
            conclusiones.append(conclusion)
            
    return conclusiones

def ejecutar_sistema():
    print("--- MOTOR DE INFERENCIA (Diagnóstico de Clima) ---")
    
    # Interacción: El usuario suministra los 'datos' (Memoria de Trabajo)
    entrada = input("¿Cómo está el clima hoy? (separa por comas, ej: lluvia, frio): ")
    
    # Procesamos la entrada para crear la memoria de trabajo
    datos_actuales = [dato.strip().lower() for dato in entrada.split(",")]
    
    print(f"\nAnalizando datos: {datos_actuales}...")
    
    # El motor de inferencia saca las conclusiones
    resultados = motor_inferencia(datos_actuales)
    
    if resultados:
        print("\n[!] CONCLUSIONES ALCANZADAS:")
        for res in resultados:
            print(f"- Basado en el conocimiento, usted debe: {res}")
    else:
        print("\n[?] El motor de inferencia no pudo concluir nada con esos datos.")

if __name__ == "__main__":
    ejecutar_sistema()