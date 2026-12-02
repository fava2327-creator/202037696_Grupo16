# ============================================================================
# UNIVERSIDAD NACIONAL ABIERTA Y A DISTANCIA - UNAD
# Curso: Lenguajes Interpretados (202037696)
# Grupo: 16
# Tarea 5: Proyecto en GitHub - Integración de Módulos
# Integrantes y Roles Técnicos:
#   1. Jhon Henry Montoya Arango      | Rol: Líder de integración
#   2. Oscar Alberto Montoya Arango   | Rol: Auditor PEP 8
#   3. Jakeline Alzate Gomez          | Rol: Redactor técnico
#   4. Frank Alejandro Vanegas Arenas | Rol: Revisor de calidad
# ============================================================================

import os
import random
import time


def limpiar_pantalla():
    """Limpia la consola según el sistema operativo."""
    os.system("cls" if os.name == "nt" else "clear")


# ============================================================================
# BLOQUE 1: SIMULACIÓN DE LÓGICA DE CONTROL
# ============================================================================


def ejecutar_autoclave():
    """Simula el diagnóstico MAX31855 y el ciclo térmico de un autoclave."""
    print("--- INGRESO DE DIAGNÓSTICO DE HARDWARE (MAX31855) ---")
    print("Ingrese '1' para activar la falla o '0' si está correcto.\n")

    bit_fault = int(input("¿Bit 16 (Fault Global) activo? [0/1]: "))
    bit_scv = int(input("¿Bit 0  (Cortocircuito a VCC) activo? [0/1]: "))
    bit_scg = int(input("¿Bit 1  (Cortocircuito a GND) activo? [0/1]: "))
    bit_oc = int(input("¿Bit 2  (Termopar Abierto) activo? [0/1]: "))

    print("\n--- DIAGNÓSTICO INICIAL DEL HARDWARE ---")

    if bit_fault == 1 or bit_scv == 1 or bit_scg == 1 or bit_oc == 1:
        print("[ERROR CRÍTICO] No se puede iniciar. Fallas detectadas:")
        if bit_fault == 1:
            print("  -> ERROR: Falla de lectura de temperatura.")
        if bit_oc == 1:
            print("  -> ERROR OC: Termopar abierto o dañado físicamente.")
        if bit_scg == 1:
            print("  -> ERROR SCG: Cortocircuito a chasis / Tierra (GND).")
        if bit_scv == 1:
            print("  -> ERROR SCV: Cortocircuito a alimentación (VCC).")

        print("\nSISTEMA BLOQUEADO. Repare el sensor antes de encender.")
        sistema_activo = False
    else:
        print("[OK] Sensor calibrado de forma segura. Sin cortocircuitos.")
        print("--- INICIANDO PROCESO DE ESTERILIZACIÓN ---\n")
        sistema_activo = True

    temperatura = 25
    tiempo_requerido = 5
    tiempo_completado = 0
    proceso_terminado = False

    while sistema_activo:
        print(f"[Lectura Sensor: {temperatura}°C] ", end="")

        if temperatura > 130:
            print("\nALERTA CRÍTICA: Parada de emergencia por sobretemperatura.")
            sistema_activo = False
        elif proceso_terminado:
            if temperatura > 30:
                print("Estado: Descargando presión y enfriando para apertura.")
                temperatura -= 10
            else:
                print("Estado: Temperatura segura. PROCESO FINALIZADO.")
                sistema_activo = False
        elif temperatura < 115:
            print("Estado: Calentando autoclave.")
            temperatura += 20
        elif 115 <= temperatura <= 121:
            tiempo_completado += 1
            print(
                f"Estado: Esterilizando... "
                f"[Progreso: {tiempo_completado}/{tiempo_requerido}]"
            )
            if tiempo_completado >= tiempo_requerido:
                print("\n¡Tiempo de esterilización alcanzado!")
                proceso_terminado = True
            else:
                temperatura += 1
        else:
            print("Estado: Alivio térmico activado.")
            temperatura -= 5


def ejecutar_gas_natural():
    """Simula el control de presión en una red de gas natural."""
    print("=" * 55)
    print("       CONTROL DE PRESIÓN EN RED DE GAS NATURAL")
    print("                  ESCENARIO 2")
    print("=" * 55)
    print("Autora: Jakeline Alzate Gómez")
    print("Curso: Lenguajes Interpretados | Grupo: 16")
    print("=" * 55 + "\n")

    presion = 1.0

    for lectura in range(10):
        print(f"Lectura {lectura + 1} | Presión: {presion:.1f} bar")

        if presion >= 6.0:
            print("CRÍTICO: Ruptura inminente. Abortar.")
            break
        elif presion < 2.0:
            print("Acción: Inyectando presión a la red")
            presion += 0.5
        elif presion <= 4.5:
            print("Acción: Flujo nominal estabilizado")
            presion += 0.1


def ejecutar_tanque():
    """Monitorea y controla el nivel hidráulico de un tanque."""
    print("=== SISTEMA DE CONTROL DE TANQUE EN PYTHON ===")
    print("Para cerrar la simulación, ingrese un nivel negativo.")
    print("-" * 45)
    monitoreo = True

    while monitoreo:
        nivel = float(input("Ingrese el nivel actual del tanque (0-100%): "))
        if nivel < 0:
            monitoreo = False
            print("Simulación finalizada por el usuario.")
        else:
            if nivel == 0 or nivel == 100:
                print("ERROR: Falla de lectura del sensor. ¡Interrupción!")
                print("Lógica bloqueada por seguridad física de la planta.")
            elif nivel < 15:
                print("Control: Bomba encendida - nivel bajo (BOMBA_ON).")
            elif 15 <= nivel <= 85:
                print("Control: Operación hidráulica normal. Estado estable.")
            else:
                print("Control: Bomba apagada - tanque lleno (BOMBA_OFF).")
            print("-" * 45)


def ejecutar_destiladora():
    """Regula el caudal de entrada de una torre destiladora."""
    print("=== CONTROL DE DESTILADORA (ESCENARIO 4) ===")
    caudal_l_min = 10.0

    for _ in range(50):
        if caudal_l_min > 25:
            print("VALIDACIÓN: Lote descartado por turbulencia.")
            break
        if caudal_l_min < 12:
            print("Ajuste: Abriendo electroválvula de entrada.")
            caudal_l_min += 1.5
        elif 12 <= caudal_l_min <= 18:
            print("Ajuste: Caudal de destilación en zona óptima.")
            caudal_l_min += 0.1
        else:
            print("Ajuste: Cerrando compuerta por exceso de flujo.")
            caudal_l_min -= 2.0
            # ============================================================================
# BLOQUE 2: MAPEO DE DATASHEETS A DICCIONARIOS
# ============================================================================


def ejecutar_bme680():
    """Consulta registros I2C del sensor ambiental BME680."""
    mapa_bme680 = {
        "0x60": {"status": True, "calib_val": 12, "limit": 100},
        "0x61": {"status": True, "calib_val": 55, "limit": 200},
        "0x62": {"status": False, "calib_val": 88, "limit": 90},
    }

    print("=== CONSULTA DE REGISTROS SENSOR BME680 ===")
    print("Direcciones disponibles: 0x60, 0x61, 0x62")

    while True:
        direccion = input(
            "\nIngrese dirección hex a consultar (o 'salir'): "
        ).strip()
        if direccion.lower() == "salir":
            print("Cerrando consulta BME680...")
            break

        dir_normalizada = direccion.lower()
        registro = mapa_bme680.get(dir_normalizada)
        if registro is None:
            print(f"Error: dirección '{direccion}' no encontrada.")
        else:
            print(registro)


def ejecutar_mpu6050():
    """Consulta registros por dirección o nombre del sensor MPU6050."""
    print("=" * 55)
    print("       MAPEO DE DATASHEETS A DICCIONARIOS")
    print("                 SENSOR MPU6050")
    print("=" * 55)
    print("Autora: Jakeline Alzate Gómez")
    print("Curso: Lenguajes Interpretados | Grupo: 16")
    print("=" * 55 + "\n")

    registro_mpu = {
        "0x3B": {
            "register_name": "ACCEL_XOUT_H",
            "bit_mask": 0xFF,
            "sampling_rate": 1000,
        },
        "0x3D": {
            "register_name": "ACCEL_YOUT_H",
            "bit_mask": 0xFF,
            "sampling_rate": 1000,
        },
        "0x6B": {
            "register_name": "PWR_MGMT_1",
            "bit_mask": 0xFF,
            "sampling_rate": 1000,
        },
    }

    print("Consulta de registros del sensor MPU6050")
    max_consultas = 10
    consultas_realizadas = 0

    while consultas_realizadas < max_consultas:
        consulta = input(
            f"\n[Consulta {consultas_realizadas + 1}/{max_consultas}] "
            "Ingrese dirección (ej. 0x3B), nombre o 'salir': "
        ).strip()

        if consulta.lower() == "salir":
            print("Fin de las consultas.")
            break

        if not consulta:
            print("Error: debe ingresar una dirección o un nombre.")
            continue

        consultas_realizadas += 1
        direccion_consulta = consulta.upper().replace("0X", "0x")
        datos = registro_mpu.get(direccion_consulta)

        if datos is None:
            for informacion in registro_mpu.values():
                if (
                    informacion.get("register_name", "").upper()
                    == consulta.upper()
                ):
                    datos = informacion
                    break

        if datos is not None:
            print("\nRegistro encontrado:")
            print(datos)
        else:
            print("\nError: no se encontró el registro solicitado.")

    if consultas_realizadas >= max_consultas:
        print("\nSe alcanzó el límite de consultas.")
        print("Programa finalizado por seguridad.")

    print("\nFin del programa.")


def ejecutar_hidrocarburos():
    """Simula lectura Modbus RTU del medidor ultrasónico TUF-2000M."""
    ficha_tecnica = {
        "Modelo": "TUF-2000M (Ultrasonic Flow Module / RTU)",
        "Voltaje de Alimentacion": "DC 8V - 36V  o  AC 10V - 30V",
        "Consumo de Potencia": "< 1.5 W",
        "Rango de Medicion (Velocidad)": "0 a ±7 m/s",
        "Salida Analogica": "4-20 mA (Activa, precision 0.1%, max 600 ohm)",
        "Salidas Digitales": "1x Salida de Pulsos (OCT) / 1x Salida de Rele",
        "Precision": "Superior al ±1.0%",
        "Protocolo de Red": "Modbus RTU / ASCII (Esclavo ID: 1)",
        "Interfaz Fisica": "RS485 (Transmision > 1000 metros)",
    }

    modbus_tuf = {
        "0x01": {
            "dec": 1,
            "unit": "m3/h",
            "multiplier": 0.1,
            "type": "Holding",
            "descripcion": "Caudal Instantaneo",
        },
        "0x03": {
            "dec": 3,
            "unit": "m/s",
            "multiplier": 0.01,
            "type": "Input",
            "descripcion": "Velocidad del Fluido",
        },
        "0x09": {
            "dec": 9,
            "unit": "m3",
            "multiplier": 1.0,
            "type": "Holding",
            "descripcion": "Totalizador Positivo",
        },
    }

    print("=" * 65)
    print("      SISTEMA DE MONITOREO HIDROCARBUROS")
    print("=" * 65)
    print(">>> ESPECIFICACIONES TÉCNICAS DEL HARDWARE (DATASHEET):")

    for clave, valor in ficha_tecnica.items():
        print(f"  • {clave.ljust(30)}: {valor}")

    print("=" * 65)
    print("[INFO] Inicializando bus Modbus virtual...")
    time.sleep(0.6)
    print("[INFO] Conexión establecida con el nodo esclavo ID: 1\n")
    print("-" * 50)

    intentos = 0
    max_intentos = 4

    print(f"[INFO] Dispone de {max_intentos} intentos de consulta por teclado.")
    print("Direcciones válidas para evaluar: 0x01, 0x03, 0x09\n")

    while intentos < max_intentos:
        intentos += 1
        print(f"--- Consulta [{intentos}/{max_intentos}] ---")
        entrada_usuario = input(
            "Ingrese la dirección hexadecimal a consultar (o 'salir'): "
        ).strip()

        if entrada_usuario.lower() == "salir":
            print("[INFO] Menú cerrado voluntariamente por el operador.")
            break

        config = modbus_tuf.get(entrada_usuario.lower())
        if not config:
            print(
                f"\n[ALERTA DE SEGURIDAD] La dirección '{entrada_usuario}' "
                "NO existe en el mapa de memoria industrial."
            )
        else:
            direccion_dec = config["dec"]
            if direccion_dec == 1:
                valor_crudo = random.randint(250, 450)
            elif direccion_dec == 3:
                valor_crudo = random.randint(120, 280)
            else:
                valor_crudo = random.randint(5000, 5020)

            valor_ingenieria = valor_crudo * config["multiplier"]
            print(f"\n {config['descripcion']} ({entrada_usuario}):")
            print(f"  Registro Tipo: {config['type']}")
            print(f"  Valor Crudo Modbus (16-bit): {valor_crudo}")
            print(
                f"  Variable de Ingeniería: "
                f"{valor_ingenieria:.2f} {config['unit']}"
            )

        print("-" * 50)
        time.sleep(0.3)

        if intentos >= max_intentos:
         print("\n[BLOQUEO DE SEGURIDAD] Límite numérico de consultas alcanzado.")
         print("[INFO] Proceso finalizado para liberar memoria de buffer.")
 

def ejecutar_analizador_redes():
    """Consulta parámetros eléctricos en un analizador Power SDM."""
    power_sdm = {
        "0x00": {
            "phase": "L1",
            "data_format": "float32",
            "alarm_threshold": 250,
        },
        "0x06": {
            "phase": "L1",
            "data_format": "float32",
            "alarm_threshold": 100,
        },
        "0x46": {
            "phase": "System",
            "data_format": "float32",
            "alarm_threshold": 65,
        },
    }

    nombres_registros = {
        "0x00": "Voltaje L1 (Phase 1 Voltage)",
        "0x06": "Corriente L1 (Phase 1 Current)",
        "0x46": "Frecuencia de red (Frequency)",
    }

    max_consultas = 6
    contador_consultas = 0
    print("Sistema de auditoría y consulta de registros")
    print(f"Control activado: Máximo {max_consultas} consultas por sesión.\n")

    while contador_consultas < max_consultas:
        contador_consultas += 1
        print(f"[Consulta {contador_consultas}/{max_consultas}]")
        direccion = input(
            "Ingrese la dirección hexadecimal del registro (o 'salir'): "
        ).strip()

        if direccion.lower() == "salir":
            print("Cierre de sesión de consulta seguro.")
            break

        dir_normalizada = direccion.lower()
        registro = power_sdm.get(dir_normalizada)
        if registro:
            nombre_legible = nombres_registros.get(
                dir_normalizada, "Registro Desconocido"
            )
            print("\n REGISTRO ENCONTRADO CON ÉXITO:")
            print(f" Variable de Red: {nombre_legible}")
            print(f" Fase asignada: {registro.get('phase')}")
            print(f" Formato de datos: {registro.get('data_format')}")
            print(f" Umbral de Alarma: {registro.get('alarm_threshold')}\n")
        else:
            print(
                f"\n ERROR CONTROLADO: La dirección '{direccion}' "
                "no existe en el hardware.\n"
            )

    if contador_consultas >= max_consultas:
        print(" ALERTA DE SEGURIDAD: Límite numérico de consultas alcanzado.")
        print("El ciclo ha sido bloqueado preventivamente.")


# ============================================================================
# PANEL PRINCIPAL DE CONTROL
# ============================================================================


def mostrar_panel_principal():
    """Despliega el menú principal de supervisión de la planta."""
    limpiar_pantalla()
    print("=" * 72)
    print("   [ PANEL CENTRAL - PLANTA DE AUTOMATIZACIÓN | UNAD GRUPO 16 ]")
    print("   ESTADO DEL SISTEMA: EN LÍNEA (ONLINE) | MODO: SUPERVISIÓN")
    print("=" * 72)

    print("\n  BLOQUE 1: SIMULACIÓN DE LÓGICA DE CONTROL")
    print("  " + "-" * 68)
    print("   [1] Escenario 1: Control de Temperatura en Autoclave (MAX31855)")
    print("   [2] Escenario 2: Control de Presión en Red de Gas Natural")
    print("   [3] Escenario 3: Control de Nivel en Tanque")
    print("   [4] Escenario 4: Control de Caudal en Destiladora")

    print("\n  BLOQUE 2: MAPEO DE DATASHEETS A DICCIONARIOS")
    print("  " + "-" * 68)
    print("   [5] Sensor Ambiental BME680 (Registros I2C)")
    print("   [6] Sensor Inercial / Giroscopio MPU6050")
    print("   [7] Sensor de Hidrocarburos TUF-2000M (Modbus RTU)")
    print("   [8] Analizador de Redes Eléctricas Trifásicas (Power SDM)")

    print("\n  CONTROL DE SISTEMA")
    print("  " + "-" * 68)
    print("   [0] APAGAR EQUIPO (Cierre seguro de estación de control)")
    print("=" * 72)


def secuencia_apagado():
    """Ejecuta el cierre ordenado de la estación de control."""
    print("\n" + "-" * 55)
    print("[SISTEMA] Iniciando protocolo de apagado seguro de planta...")
    time.sleep(0.6)
    print("[SISTEMA] Cerrando buses de comunicación (I2C / Modbus RTU)...")
    time.sleep(0.6)
    print("[SISTEMA] Guardando logs de sesión y liberando memoria...")
    time.sleep(0.6)
    print("[SISTEMA] EQUIPO APAGADO DE FORMA SEGURA. ¡Hasta luego!")
    print("-" * 55)


def iniciar_sistema():
    """Bucle principal de enrutamiento de módulos de la planta."""
    programas = {
        "1": ("Control Autoclave (MAX31855)", ejecutar_autoclave),
        "2": ("Control Red Gas Natural", ejecutar_gas_natural),
        "3": ("Control Nivel Tanque", ejecutar_tanque),
        "4": ("Control Destiladora", ejecutar_destiladora),
        "5": ("Diccionario Sensor BME680", ejecutar_bme680),
        "6": ("Diccionario Sensor MPU6050", ejecutar_mpu6050),
        "7": ("Diccionario Hidrocarburos TUF-2000M", ejecutar_hidrocarburos),
        "8": ("Diccionario Analizador Redes SDM", ejecutar_analizador_redes),
    }

    while True:
        mostrar_panel_principal()
        opcion = input("\n>> Seleccione el módulo a ejecutar [0-8]: ").strip()

        if opcion == "0":
            secuencia_apagado()
            break
        elif opcion in programas:
            nombre_modulo, funcion_ejecutar = programas[opcion]
            limpiar_pantalla()
            print("=" * 72)
            print(f"  EJECUTANDO MÓDULO: {nombre_modulo.upper()}")
            print("  (Al finalizar o escribir 'salir', volverá al panel)")
            print("=" * 72 + "\n")

            try:
                funcion_ejecutar()
            except Exception as error:
                print(f"\n[ERROR EN MÓDULO] Se detectó una falla: {error}")

            input("\n>> Presione [ENTER] para regresar al panel principal...")
        else:
            print("\n[ALERTA] Comando no reconocido. Ingrese un número [0-8].")
            time.sleep(1.2)


if __name__ == "__main__":
    iniciar_sistema()
