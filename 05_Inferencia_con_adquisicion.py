# inferencia_con_adquisicion.py

# Base de conocimiento inicial
base_conocimiento = {
    "pantalla_negra": "verificar cable de video",
    "sin_audio": "revisar controladores de sonido"
}

def motor_con_adquisicion():
    print("--- MOTOR DE INFERENCIA CON ADQUISICIÓN ACTIVA ---")
    
    falla = input("Ingrese el problema detectado: ").strip().lower()

    # Intento de inferencia
    if falla in base_conocimiento:
        conclusion = base_conocimiento[falla]
        print(f"\n[!] Conclusión alcanzada: {conclusion}")
    else:
        # Si el conocimiento es limitado, se activa el subsistema de adquisición
        print(f"\n[?] El motor no conoce la solución para '{falla}'.")
        print("Activando subsistema de adquisición de conocimiento...")
        
        nueva_solucion = input(f"Usuario, ¿cuál es la solución para '{falla}'?: ").strip().lower()
        
        # Se incorpora el conocimiento para continuar el proceso
        base_conocimiento[falla] = nueva_solucion
        print(f"\n[+] Conocimiento adquirido. El motor ahora puede concluir: {base_conocimiento[falla]}")

if __name__ == "__main__":
    motor_con_adquisicion()
    print(f"\nBase de conocimiento actualizada para futuras consultas: {base_conocimiento}")