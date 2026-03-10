class CuentaBancaria:
    def __init__(self, saldo):
        self.__saldo = saldo  # atributo privado

    def __validar_monto(self, monto):  # método privado
        return monto > 0

    def depositar(self, monto):
        if self.__validar_monto(monto):
            self.__saldo += monto
            print("Depósito exitoso")
        else:
            print("Monto inválido")

    def mostrar_saldo(self):
        print("Saldo actual:", self.__saldo)

c = CuentaBancaria(100)
c.depositar(50)
c.mostrar_saldo()