# subsistema_explicacion.py

# Base de conocimiento con 'razonamiento' incluido
base_conocimiento = {
    "humo_blanco": {
        "conclusion": "vapor de agua en el escape",
        "razon": "El humo blanco suele ser condensación o fuga de refrigerante, no combustión de aceite."
    },
    "humo_azul": {
        "conclusion": "quema de aceite",
        "razon": "El color azulado indica que el aceite del motor está pasando a la cámara de combustión."
    }
}

def ejecutar_diagnostico():
    print("--- DIAGNÓSTICO VEHICULAR CON EXPLICACIÓN ---")
    sintoma = input("Describa el color del humo (blanco/azul): ").strip().lower()

    if sintoma in base_conocimiento:
        resultado = base_conocimiento[sintoma]
        
        # 1. El sistema da la conclusión
        print(f"\n[!] CONCLUSIÓN: {resultado['conclusion']}")
        
        # 2. Interacción para el Subsistema de Explicación
        ver_mas = input("\n¿Desea saber por qué el sistema concluyó esto? (s/n): ").strip().lower()
        
        if ver_mas == 's':
            # El subsistema de explicación revela el proceso/razonamiento
            print(f"\n[SUBSISTEMA DE EXPLICACIÓN]: {resultado['razon']}")
        else:
            print("Entendido. Proceso finalizado.")
    else:
        print("\n[?] Síntoma no registrado en la base de conocimiento.")

if __name__ == "__main__":
    ejecutar_diagnostico()