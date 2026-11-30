# SIMULACION ANALIZADOR DE REDES ELECTRICAS TRIFASICAS CONFIGURACION OPTIMIZADA DE REGISTROS (ESCENARIO 4)
#grupo 202037696_16
# grupo 202037696_16
power_sdm = {
"0x00": {
"phase": "L1",
"data_format": "float32",
"alarm_threshold": 250
},
"0x06": {
"phase": "L1",
"data_format": "float32",
"alarm_threshold": 100
},
"0x46": {
"phase": "System",
"data_format": "float32",
"alarm_threshold": 65
}
}
#diccionario para la traducción del nombre para la terminal
Nombres_registros = {
"0x00": "Voltaje L1 (Phase 1 voltaje) ",
"0x06": "Corriente L1 (Phase 1 Current)",
"0x46": "Frecuencia de red (Frequency)"
}
MAX_CONSULTAS = 6
contador_consultas = 0
print("sistema de auditoria y consulta de registros")
print(f"Control de seguridad activado: Máximo {MAX_CONSULTAS} consultas por sesión.\n")
while contador_consultas < MAX_CONSULTAS:
contador_consultas += 1
print(f"[Consulta {contador_consultas}/{MAX_CONSULTAS}]")
dirección = input("ingrese la dirección hexadecimal del registro (o 'salir'): ").strip()
if dirección.lower() == 'salir':
print("Cierre de sesión de consulta seguro.")
break
# Metodo seguro .get() para extraer el sub-diccionario
registro = power_sdm.get(dirección)
if registro:
# extrae de forma segura el nombre legible por humanos
nombre_legible = Nombres_registros.get(dirección, "Registro Desconocido")
print("\n REGISTRO ENCONTRADO CON ÉXITO:")
print(f" Variable de Red: {nombre_legible}") # le damos sentido al código para el
5
usuario
print(f" Fase asignada: {registro.get('phase')}")
print(f" Formato de datos: {registro.get('data_format')}")
print(f" Umbral de Alarma: {registro.get('alarm_threshold')}\n")
else:
print(f"\n ERROR CONTROLADO: La dirección '{dirección}' no existe en el hardware.\n.")
if contador_consultas >= MAX_CONSULTAS:
print(" ALERTA DE SEGURIDAD: se alcanzo el limite numerico de consultas permitidas.")
print("El ciclo ha sido bloqueado preventivamente.")
