import random

class AgenteInteligente:
    def __init__(self):
        self.entorno = {
            "A": random.choice(["limpio", "sucio"]),
            "B": random.choice(["limpio", "sucio"])
        }
        self.posicion = random.choice(["A", "B"])
        self.memoria = []  # Guarda historial de acciones
        self.pasos = 0
        self.max_pasos = 10  # Medida de seguridad

    def percibir(self):
        return self.entorno[self.posicion]

    def actuar(self):
        if self.pasos >= self.max_pasos:
            print("Límite de pasos alcanzado. Deteniendo agente.")
            return False
        
        estado = self.percibir()
        print(f"\nPaso {self.pasos + 1}")
        print(f"Posición: {self.posicion}")
        print(f"Estado: {self.entorno}")

        if estado == "sucio":
            print("Acción: Limpiar")
            self.entorno[self.posicion] = "limpio"
            self.memoria.append((self.posicion, "limpiar"))
        else:
            nueva_pos = "B" if self.posicion == "A" else "A"
            print(f"Acción: Moverse a {nueva_pos}")
            self.memoria.append((self.posicion, f"mover a {nueva_pos}"))
            self.posicion = nueva_pos
        
        self.pasos += 1
        return True

    def ejecutar(self):
        print(f"Inicio en {self.posicion}")
        while "sucio" in self.entorno.values():
            if not self.actuar():
                break
        
        print("\nEntorno final:", self.entorno)
        print("Historial:", self.memoria)
        print("Total pasos:", self.pasos)

agente = AgenteInteligente()
agente.ejecutar()