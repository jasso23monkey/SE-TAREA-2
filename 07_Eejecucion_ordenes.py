# ejecucion_ordenes.py
import time

# --- BASE DE CONOCIMIENTO ---
reglas = {
    "critico": "apagar_sistema",
    "advertencia": "activar_ventiladores",
    "normal": "mantener_operacion"
}

# --- SUBSISTEMA DE EJECUCIÓN DE ÓRDENES ---
def ejecutar_accion(accion):
    """
    Simula el Subsistema de Ejecución de Órdenes iniciando acciones físicas.
    """
    print(f"\n[SISTEMA DE EJECUCIÓN] Iniciando acción: {accion.upper()}...")
    
    if accion == "apagar_sistema":
        print(">>> ENVIANDO SEÑAL DE CORTE DE ENERGÍA...")
        time.sleep(1)
        print(">>> SISTEMA FUERA DE LÍNEA POR SEGURIDAD.")
    elif accion == "activar_ventiladores":
        print(">>> AJUSTANDO RPM DE VENTILADORES AL 100%...")
        time.sleep(1)
        print(">>> FLUJO DE AIRE INCREMENTADO.")
    else:
        print(">>> No se requieren cambios en el hardware.")

def motor_inferencia_y_accion():
    print("--- MONITOR DE TEMPERATURA INDUSTRIAL ---")
    try:
        temp = float(input("Ingrese la temperatura actual del sensor (°C): "))
        
        # Lógica del Motor de Inferencia para determinar el estado
        if temp > 90:
            estado = "critico"
        elif temp > 70:
            estado = "advertencia"
        else:
            estado = "normal"
        
        print(f"\n[Motor de Inferencia] Estado detectado: {estado.upper()}")
        
        # Se obtiene la orden del conocimiento
        orden = reglas[estado]
        
        # El subsistema de ejecución toma la orden y ACTÚA
        ejecutar_accion(orden)
        
    except ValueError:
        print("Error: Ingrese un valor numérico válido.")

if __name__ == "__main__":
    motor_inferencia_y_accion()