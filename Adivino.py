import random
intentos = 4

for i in range(5):

    number = random.randint(1,20)

    rj = int(input("intenta adivinar el numero es desde 1 a 20"))

    if rj == number:
        print("felicidades acertaste")
    else:
        print("fallaste te quedan",intentos,"intentos")
        intentos = intentos - 1