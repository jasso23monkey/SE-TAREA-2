# componente_humana_y_base.py

# --- BASE DE CONOCIMIENTO (Permanente) ---
# Representa el conocimiento estructurado por el Ingeniero del Conocimiento
# basándose en lo aportado por el experto humano.
base_conocimiento = {
    "reglas": [
        {"condicion": "el motor no arranca", "resultado": "revisar batería"},
        {"condicion": "luces tenues", "resultado": "batería baja"},
        {"condicion": "humo negro", "resultado": "revisar mezcla de combustible"}
    ]
}

# --- MEMORIA DE TRABAJO (Efímera) ---
# Aquí se almacenan los DATOS específicos de la aplicación particular.
# Estos datos son temporales y se destruyen o limpian tras la sesión.
memoria_trabajo = {
    "sintoma_observado": "el motor no arranca",
    "id_usuario": 101,
    "fecha_consulta": "2026-04-21"
}

def mostrar_arquitectura_basica():
    print("--- Sistema Experto: Diagnóstico Automotriz ---")
    print(f"Dato en Memoria de Trabajo: {memoria_trabajo['sintoma_observado']}")
    
    # El sistema busca en la Base de Conocimiento usando los Datos
    for regla in base_conocimiento["reglas"]:
        if regla["condicion"] == memoria_trabajo["sintoma_observado"]:
            print(f"Resultado sugerido por el conocimiento: {regla['resultado']}")

if __name__ == "__main__":
    mostrar_arquitectura_basica()