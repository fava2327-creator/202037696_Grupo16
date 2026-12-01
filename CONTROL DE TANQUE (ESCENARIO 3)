# SIMULACION INTERACTIVA DE CONTROL DE TANQUE (ESCENARIO 3)
# realizado por Oscar Montoya Arango
# lenguajes interpretados
# grupo 202037696_16
print("=== SISTEMA DE CONTROL DE TANQUE EN PYTHON ===")
print("para cerrar la simulación, ingrese un nivel negativo")
print("-----------------------------------")
monitoreo = True
while monitoreo:
#1. Adquisición de datos por pantalla(espera que el usuario digite el nivel
nivel = float(input("ingrese el nivel actual del tanque (0-100%):"))
#criterio de escape seguro para cerrar la válvula de la terminal
if nivel < 0:
monitoreo = False
print("simulación finalizada por el usuario.")
else:
# 2. Validación prioritaria de falla critica (interrupción por hardware)
if nivel == 0 or nivel == 100:
print("ERROR: falla de lectura del sensor. ¡interrupción disparada!")
print("lógica bloqueada por seguridad física de la planta.")
print("--------------------")
# 3. Evaluación de umbrales operativos según el datasheet
elif nivel < 15:
print("control bomba encendida-nivel bajo(bomba_on.")
print("--------------------")
# 3. Evaluación de umbrales operativos según el datasheet
elif 15 <= nivel <= 85:
print("control: operación hidráulica normal. estado estable")
print("--------------------")
else:
print("control: bomba apagada – tanque lleno (bomba_off")
print("--------------------")
