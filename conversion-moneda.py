# Paso 1: Definir valor actual del euro y el dolar con respecto al peso mexicano

tipo_cambio_eur_a_mxn = 23.70   # En un caso mas realista se consultaria una base de datos o una API para obtener informacion actualizada
tipo_cambio_usd_a_mxn = 20.75   # En un caso mas realista se consultaria una base de datos o una API para obtener informacion actualizada


# Paso 2: Solicitar al usuario el tipo de conversion (euro a mxn o usd a mxn)

tipo_conversion = input("Ingrese la moneda origen para la conversion (EUR/USD): ")

# Paso 3: Solicitar al usuario el monto a convertir

monto_a_convertir = float(input("Ingrese el monto a convertir: "))


# Paso 4: Realizar la conversion utilizando el tipo de cambio correspondiente
# Paso 5: Mostrar el resultado de la conversion al usuario

if tipo_conversion.upper() == "EUR":
    resultado = monto_a_convertir * tipo_cambio_eur_a_mxn
    print("El resultado de la conversion de EUR a MXN es: ", resultado)
elif tipo_conversion.upper() == "USD":
    resultado = monto_a_convertir * tipo_cambio_usd_a_mxn
    print("El resultado de la conversion de USD a MXN es: ", resultado)
else:
    print("No esta disponible este tipo de conversion actualmente")
    
