# representa un vehiculo a gasolina generico

# Clase padre: Carro
class Carro:
    # constructor (método que representa los atributos del carro)
    def __init__(self, marca, color, velocidad_max):
        self.marca = marca               # marca del carro
        self.color = color               # color del carro
        self.velocidad = 0               # velocidad inicial siempre es 0
        self.velocidad_max = velocidad_max  # límite de velocidad 
        self.encendido = False           # el carro inicia apagado

    # método para encender el carro
    def encender(self):
        if not self.encendido:
            self.encendido = True
            return f"El {self.marca} está encendido."
        return f"El {self.marca} ya estaba encendido."

    # método para acelerar el carro
    def acelerar(self, aumento):
        if not self.encendido:
            return "No puedes acelerar, el carro está apagado."

        # si la velocidad no supera el máximo, se aumenta normalmente
        if self.velocidad + aumento <= self.velocidad_max:
            self.velocidad += aumento
        else:
            # si supera el límite, queda en la velocidad máxima
            self.velocidad = self.velocidad_max    

        return f"Velocidad actual: {self.velocidad} km/h"
    
    # método para frenar
    def frenar(self):
        self.velocidad = 0  # al frenar la velocidad es 0
        return f"El {self.marca} se ha detenido."
    
    # representación en texto del objeto
    def __str__(self):
        return f"Carro {self.marca} de color {self.color}"


# Clase hija: CarroElectrico (hereda de Carro)
class CarroElectrico(Carro):
    def __init__(self, marca, color, velocidad_max, bateria_max):
        # super() llama al constructor de la clase padre
        super().__init__(marca, color, velocidad_max)
        self.bateria_max = bateria_max
        self.bateria = bateria_max  # inicia con batería llena

    # método para cargar la batería
    def cargar(self):
        self.bateria = self.bateria_max
        return "Batería cargada al 100%."

    # polimorfismo: reemplazamos acelerar() del padre
    def acelerar(self, aumento):
        if not self.encendido:
            return "El carro está apagado. Enciéndelo primero."

        if self.bateria <= 0:
            return "Batería agotada, no puedes acelerar."

        # llamamos al método acelerar original del padre (Carro)
        mensaje_velocidad = super().acelerar(aumento)

        # cada aceleración consume batería 
        self.bateria -= 5

        # mostrar velocidad + nivel de batería 
        return f"{mensaje_velocidad} | Nivel de batería: {self.bateria}%"
    
    # representación en texto del objeto
    def __str__(self):
        return f"Carro eléctrico {self.marca} de color {self.color}"


# creamos un carro normal a gasolina 
carro_gasolina = Carro("Mazda", "Rojo", 180)

# probamos los métodos del carro 
print(carro_gasolina.encender())
print(carro_gasolina.acelerar(60))
print(carro_gasolina.frenar())
print(carro_gasolina, "\n")  # impresión del objeto usando __str__

# Creamos un carro eléctrico (hereda de Carro)
carro_electrico = CarroElectrico("Tesla", "Negro", 250, 100)

# Probamos sus métodos personalizados
print(carro_electrico.encender())
print(carro_electrico.acelerar(100))
print(carro_electrico.acelerar(200))   # Limita velocidad + consumo batería
print(carro_electrico.frenar())
print(carro_electrico)
