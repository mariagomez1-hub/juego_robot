import time

from _robotuno ataque import RobotAtaque
from _robotdos import robot dos


def ejecutar_combate():
    atacante = RobotAtaque(nombre="robotuno", bateria=95, escudo=35)
    defensor = OBAMA(nombre="robotdos", bateria=80, escudo=30)

    print("Estado inicial:")
    print(atacante)
    print(defensor)
    print("---")

    turno = 1
    while atacante.esta_activo() and defensor.esta_activo():
        print(f"Turno {turno}:")
        atacante.atacar(defensor)
        print(defensor)

        if not defensor.esta_activo():
            break

        defensor.atacar(atacante)
        print(atacante)

        if not atacante.esta_activo():
            break

        defensor.recargar()
        print(defensor)
        print("---")
        turno += 1

    print("=== Resultado ===")
    if defensor.esta_activo():
        print(f"{atacante.nombre} ha perdido.")
        print(f"{defensor.nombre} es el ganador.")
    else:
        print(f"{defensor.nombre} ha perdido.")
        print(f"{atacante.nombre} es el ganador.")


if __name__ == "__main__":
    ejecutar_combate()import time

from _robotuno ataque import RobotAtaque
from _OBAMA import OBAMA


def ejecutar_combate():
    atacante = RobotAtaque(nombre="robotuno", bateria=95, escudo=35)
    defensor = robotdos(nombre="robotdos", bateria=80, escudo=30)

    print("Estado inicial:")
    print(atacante)
    print(defensor)
    print("---")

    turno = 1
    while atacante.esta_activo() and defensor.esta_activo():
        print(f"Turno {turno}:")
        atacante.atacar(defensor)
        print(defensor)

        if not defensor.esta_activo():
            break

        defensor.atacar(atacante)
        print(atacante)

        if not atacante.esta_activo():
            break

        defensor.recargar()
        print(defensor)
        print("---")
        turno += 1

    print("=== Resultado ===")
    if defensor.esta_activo():
        print(f"{atacante.nombre} ha perdido.")
        print(f"{defensor.nombre} es el ganador.")
    else:
        print(f"{defensor.nombre} ha perdido.")
        print(f"{atacante.nombre} es el ganador.")


if __name__ == "__main__":
    ejecutar_combate()