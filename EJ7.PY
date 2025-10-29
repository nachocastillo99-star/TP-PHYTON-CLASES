class CuentaBancaria:
    def __init__(self, titular, saldo=0):
        self.titular = titular
        self.saldo = saldo

    def depositar(self, monto):
        self.saldo += monto
        print(f"Depósito de ${monto}. Nuevo saldo: ${self.saldo}")

    def extraer(self, monto):
        if monto <= self.saldo:
            self.saldo -= monto
            print(f"Extracción de ${monto}. Nuevo saldo: ${self.saldo}")
        else:
            print("Fondos insuficientes.")

    def mostrar_saldo(self):
        print(f"Saldo actual: ${self.saldo}")

# Ejemplo de uso
cuenta = CuentaBancaria("Ana", 1000)
cuenta.mostrar_saldo()
cuenta.depositar(500)
cuenta.extraer(300)
cuenta.extraer(1500)
