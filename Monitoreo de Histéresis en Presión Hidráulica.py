# Monitoreo de Histéresis en Presión Hidráulica (ESCENARIO 3)
# realizado por Oscar Montoya Arango
# lenguajes interpretados
# grupo 202037696_16
UMBRAL_PRESION_ALTA_BAR = 5.0
historico_presion_bar = [1.2, 3.4, 5.6, 2.1, 4.5] * 3000
def verificar_cambios_histeresis(
lectura_actual: float,
historico: list[float]
) -> None:
# evalúa la lectura del transductor
# actualiza el Historico de RAM
historico.append(lectura_actual)
if lectura_actual > UMBRAL_PRESION_ALTA_BAR:
print(f"ALERTA:{lectura_actual} bar > 5.0 bar")
else:
print(f"NORMAL: {lectura_actual} bar")
