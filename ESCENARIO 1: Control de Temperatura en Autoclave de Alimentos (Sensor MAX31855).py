print("--- INGRESO DE DIAGNÓSTICO DE HARDWARE (MAX31855) ---")
print("Ingrese '1' para activar la falla o '0' si el circuito está correcto.\n")

# Lectura interactiva de bits por consola
bit_fault = int(input("¿Bit 16 (Fault Global) activo? [0/1]: "))
bit_scv   = int(input("¿Bit 0  (Cortocircuito a VCC) activo? [0/1]: "))
bit_scg   = int(input("¿Bit 1  (Cortocircuito a GND) activo? [0/1]: "))
bit_oc    = int(input("¿Bit 2  (Termopar Abierto) activo? [0/1]: "))

print("\n--- DIAGNÓSTICO INICIAL DEL HARDWARE ---")

# VERIFICACIÓN DE SEGURIDAD PRE-ARRANQUE
if bit_fault == 1 or bit_scv == 1 or bit_scg == 1 or bit_oc == 1:
    print("[ERROR CRÍTICO] No se puede iniciar el sistema. Fallas mecánicas/eléctricas:")
    if bit_fault == 1:
            print("  ->ERROR falla de lectura de temperatura.")
    if bit_oc == 1:
        print("  -> ERROR OC: Termopar abierto o dañado físicamente.")
    if bit_scg == 1:
        print("  -> ERROR SCG: Cortocircuito a chasis metálico / Tierra (GND).")
    if bit_scv == 1:
        print("  -> ERROR SCV: Cortocircuito a línea de alimentación (VCC).")
        
    print("\nSISTEMA BLOQUEADO. Repare el sensor antes de volver a encender.")
    sistema_activo = False  # Bloquea el arranque
else:
    print("[OK] Sensor calibrado de forma segura. Sin cortocircuitos ni rupturas.")
    print("--- INICIANDO PROCESO DE ESTERILIZACIÓN ---\n")
    sistema_activo = True

# Inicialización de variables operativas
temperatura = 25  # Inicia frío (Temperatura ambiente)

# CONTROL DE TIEMPO DE ESTERILIZACIÓN
tiempo_esterilizacion_requerido = 5  # El proceso debe durar 5 ciclos estables
tiempo_completado = 0
proceso_terminado = False

# BUCLE DE OPERACIÓN (Solo se ejecuta si pasó el Pre-Arranque de seguridad)
while sistema_activo:
    print(f"[Lectura Sensor: {temperatura}°C] ", end="")
    
    # 1. Parada de Emergencia por seguridad de software
    if temperatura > 130:
        print("\nALERTA CRÍTICA: Parada de emergencia física por sobretemperatura.")
        sistema_activo = False
        
    # 2. Si el tiempo ya se cumplió, el sistema debe enfriarse por completo y apagarse
    elif proceso_terminado:
        if temperatura > 30:
            print("Estado: Descargando presión y enfriando para apertura segura.")
            temperatura -= 10  # Enfriamiento rápido final
        else:
            print("Estado: Autoclave a temperatura segura. PROCESO FINALIZADO CON ÉXITO.")
            sistema_activo = False 
            
    # 3. Calentamiento inicial
    elif temperatura < 115:
        print("Estado: Calentando autoclave.")
        temperatura += 20  # Sube rápido para la simulación
        
    # 4. Fase Estable (Aquí sumamos tiempo)
    elif 115 <= temperatura <= 121:
        tiempo_completado += 1
        print(f"Estado: Esterilizando... [Progreso: {tiempo_completado}/{tiempo_esterilizacion_requerido}]")
        
        if tiempo_completado >= tiempo_esterilizacion_requerido:
            print("\n¡Tiempo de esterilización alcanzado!")
            proceso_terminado = True  # Activamos la bandera de apagado
        else:
            temperatura += 1  # Pequeña oscilación controlada
            
    # 5. Control de sobretemperatura leve
    else:
        print("Estado: Alivio térmico activado.")
        temperatura -= 5 
