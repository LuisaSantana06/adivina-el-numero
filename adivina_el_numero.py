# Adivina el número: Mía, la perrita de pan, piensa un número y tú lo descubres.
import random

INTENTOS_MAXIMOS = 7

numero_secreto = random.randint(1, 100)
gano = False

print("🐶🍞 ¡Guau! Soy Mía. Pensé un número del 1 al 100.")
print(f"Tienes {INTENTOS_MAXIMOS} intentos para adivinarlo.")

for intento in range(1, INTENTOS_MAXIMOS + 1):
    respuesta = input(f"Intento {intento}: ")

    # Si no escribió un número, se avisa y se pierde el intento.
    if not respuesta.isdecimal():
        print("Eso no es un número. ¡Perdiste un intento!")
        continue

    numero = int(respuesta)

    if numero == numero_secreto:
        gano = True
        break
    elif numero < numero_secreto:
        print("Mi número es más alto.")
    else:
        print("Mi número es más bajo.")

if gano:
    print(f"¡Lo lograste en {intento} intentos! Mía mueve la cola.")
else:
    print(f"Se acabaron los intentos. Era el {numero_secreto}.")
