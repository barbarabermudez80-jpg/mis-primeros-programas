horas = int(input("¿Cuántas horas trabajás por semana? "))
precio_dolar = int(input("¿Cuánto querés ganar por hora en dólares? "))
dolar_hoy = int(input("¿A cuánto está el dólar hoy en pesos? "))
sueldo_dolar = horas * precio_dolar * 4
sueldo_pesos = sueldo_dolar * dolar_hoy
print("Vas a ganar", sueldo_dolar, "dólares por mes")
print("Que son", sueldo_pesos, "pesos, Genesis")