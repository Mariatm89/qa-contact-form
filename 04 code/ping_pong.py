# Escriba un programa que imprima los números enteros del 1 al 100. 
# Pero para los múltiplos de tres, imprima "ping" en lugar del número 
# Para los múltiplos de cinco escribe "pong". 
# Para números que son múltiplos de tres y cinco imprimir "PingPong


for n in range(1, 101):
    if n % 15 == 0:
        print("PingPong")
    elif n % 3 == 0:
        print("ping")
    elif n % 5 == 0:
        print("pong")
    else:
        print(n)

        