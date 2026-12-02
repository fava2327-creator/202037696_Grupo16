import random
import time

# ---------------------------------------------------------------------
# CONFIGURACIÓN TÉCNICA DEL HARDWARE (DATASHEET REAL TUF-2000M)
# ---------------------------------------------------------------------
FICHA_TECNICA = {
    "Modelo": "TUF-2000M (Ultrasonic Flow Module / RTU)",
    "Voltaje de Alimentacion": "DC 8V - 36V  o  AC 10V - 30V",
    "Consumo de Potencia": "< 1.5 W",
    "Rango de Medicion (Velocidad)": "0 a ±7 m/s",
    "Salida Analogica": "4-20 mA (Activa, precision 0.1%, carga max 600 ohm)",
    "Salidas Digitales": "1x Salida de Pulsos (OCT) / 1x Salida de Rele",
    "Precision": "Superior al ±1.0%",
    "Protocolo de Red": "Modbus RTU / ASCII (Esclavo ID: 1)",
    "Interfaz Fisica": "RS485 (Transmision > 1000 metros)"
}

# ---------------------------------------------------------------------
# Mapa de Registros Corregido y Estructurado
# ---------------------------------------------------------------------
# Se indexan las llaves como cadenas de texto ("0x01") para recibir la entrada directa del usuario
MODBUS_TUF = {
    "0x01": {"dec": 1, "unit": "m3/h", "multiplier": 0.1, "type": "Holding", "descripcion": "Caudal Instantaneo"},
    "0x03": {"dec": 3, "unit": "m/s", "multiplier": 0.01, "type": "Input", "descripcion": "Velocidad del Fluido"},
    "0x09": {"dec": 9, "unit": "m3", "multiplier": 1.0, "type": "Holding", "descripcion": "Totalizador Positivo"}
}

# SIMULACION SENSOR TUF-2000M
def leer_sensor_tuf_simulado_interactivo(direccion_hex: str):
    """
    Simula la lectura física del sensor TUF-200M cuando no hay hardware conectado.
    Aplica el mapa de registros O(1) con el método seguro .get().
    """
    # Cumplimiento estricto: Búsqueda indexada segura sin usar ciclos 'for'
    config = MODBUS_TUF.get(direccion_hex)
    
    if not config:
        print(f"\n[ALERTA DE SEGURIDAD] La dirección '{direccion_hex}' NO existe en el mapa de memoria industrial.")
        return None

    # SIMULACIÓN DE HARDWARE: Genera valores crudos Modbus realistas según la variable
    direccion_dec = config["dec"]
    if direccion_dec == 1:
        valor_crudo = random.randint(250, 450)    # Simulando entre 25.0 y 45.0 m3/h
    elif direccion_dec == 3:
        valor_crudo = random.randint(120, 280)    # Simulando entre 1.20 y 2.80 m/s
    elif direccion_dec == 9:
        valor_crudo = random.randint(5000, 5020)  # Simulando metros cúbicos acumulados
    
    # LÓGICA DE INGENIERÍA: Aplicación estricta del multiplicador del Datasheet
    valor_ingenieria = valor_crudo * config["multiplier"]
    
    # Salida estética adaptada al diseño del estudiante
    print(f"\n {config['descripcion']} ({direccion_hex}):")
    print(f"  Registro Tipo: {config['type']}")
    print(f"  Valor Crudo Modbus (16-bit): {valor_crudo}")
    print(f"  Variable de Ingeniería: {valor_ingenieria:.2f} {config['unit']}")
    
    return valor_ingenieria

# ---------------------------------------------------------------------
# EJECUCIÓN Y GENERACIÓN DE REPORTES EN TERMINAL INTERACTIVA
# ---------------------------------------------------------------------
if __name__ == "__main__":
    print("=" * 65)
    print("      SISTEMA SCADA DE MONITOREO HIDROCARBUROS")
    print("=" * 65)
    print(">>> ESPECIFICACIONES TÉCNICAS DEL HARDWARE (DATASHEET):")
    
    for clave, valor in FICHA_TECNICA.items():
        print(f"  • {clave.ljust(30)}: {valor}")
        
    print("=" * 65)
    print("[INFO] Inicializando bus Modbus virtual...")
    time.sleep(0.6)
    print("[INFO] Conexión establecida con el nodo esclavo ID: 1\n")
    print("-" * 50)

    # Control numérico de ciclos exigido en la guía de actividades (Evita desbordamiento de memoria)
    intentos = 0
    MAX_INTENTOS = 4  
    
    print(f"[INFO] Dispone de {MAX_INTENTOS} intentos de consulta por teclado.")
    print("Direcciones válidas para evaluar: 0x01, 0x03, 0x09\n")
    
    while intentos < MAX_INTENTOS:
        intentos += 1
        print(f"--- Consulta [{intentos}/{MAX_INTENTOS}] ---")
        entrada_usuario = input("Ingrese la dirección hexadecimal a consultar (o 'salir'): ").strip()
        
        if entrada_usuario.lower() == 'salir':
            print("[INFO] Menú SCADA cerrado voluntariamente por el operador.")
            break
            
        # Ejecuta la función analítica segura
        leer_sensor_tuf_simulado_interactivo(entrada_usuario)
        print("-" * 50)
        time.sleep(0.3)
        
    if intentos >= MAX_INTENTOS:
        print("\n[BLOQUEO DE SEGURIDAD] Límite numérico de consultas en terminal alcanzado.")
        print("[INFO] Proceso finalizado de forma limpia para liberar memoria de buffer.")
