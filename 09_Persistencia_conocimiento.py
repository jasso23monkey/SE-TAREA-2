# persistencia_conocimiento.py
import json
import os

# Nombre del archivo que funcionará como Base de Conocimiento permanente
ARCHIVO_BASE = "base_conocimiento.json"

def cargar_conocimiento():
    """Carga las reglas desde el archivo JSON o crea una base inicial si no existe."""
    if os.path.exists(ARCHIVO_BASE):
        with open(ARCHIVO_BASE, 'r') as f:
            return json.load(f)
    # Conocimiento inicial por defecto si el archivo es nuevo
    return {"fuga_aceite": "cambiar empaques"}

def guardar_conocimiento(base):
    """Guarda la base de conocimiento actualizada en el archivo JSON."""
    with open(ARCHIVO_BASE, 'w') as f:
        json.dump(base, f, indent=4)

def sistema_experto_persistente():
    print("--- SISTEMA CON MEMORIA PERMANENTE (JSON) ---")
    base_conocimiento = cargar_conocimiento()
    
    falla = input("Ingrese el problema a diagnosticar: ").strip().lower()

    if falla in base_conocimiento:
        print(f"\n[Motor] Solución encontrada: {base_conocimiento[falla]}")
    else:
        print("\n[!] El sistema no reconoce esta falla.")
        # Subsistema de Adquisición y Aprendizaje
        nueva_solucion = input(f"¿Cuál es la solución para '{falla}'?: ").strip().lower()
        
        # Actualizamos la base en memoria
        base_conocimiento[falla] = nueva_solucion
        
        # PERSISTENCIA: Guardamos en el 'disco' para que no se pierda
        guardar_conocimiento(base_conocimiento)
        print("\n[+] Éxito: El conocimiento ha sido grabado permanentemente en el archivo JSON.")

if __name__ == "__main__":
    sistema_experto_persistente()