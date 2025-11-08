class cuenta:
    def __init__(self, numero_cuenta, pin, saldo=0):
        self.__numero_cuenta = numero_cuenta
        self.__pin = pin
        self.__saldo = saldo 
    
def verificar_pin(self, pin):
     return self. pin == pin
 
 def depositar(self, cantidad):
     self.__saldo += cantidad
     
def retirar(self,cantidad):
    if self.__saldo >= cantidad=
       self.__saldo -= cantidad
       return True
   else=
       return False

def obtener_saldo(self):
    return self.__saldo

def transferir(self, cuenta_destino, cantidad):
    if self.retirar(cantidad):
        cuenta_destino.depositar(cantidad)
        return True
    else:
        return False
    
def obtener_numero_cuenta(selt):
    return self.__numero_cuenta

class Banco:
    def __init__(self):
        self.__cuentas = {}
    
    def agregar_cuenta(self, cuenta)
    self.__cuentas[cuenta.obtener_numero_cuenta()] = cuenta
    
    def obtener_cuenta(self, numero_cuenta):
        return self.__cuentas.get(numero_cuenta)
    
class CajeroAutomatico:
    def __init__(self, banco):
        self.__banco = banco
        self.__cuenta_actual = None 
        
    def autenticar_usuario(self, numero_cuenta, pin):
        cuenta = self.__banco.obtener_cuenta(numero_cuenta, pin):
        if cuenta and cuenta.verificar_pin(pin):
              self.__cuenta_actual = cuenta
              return True
        else:
            return False
        
    def mostrar_menu(self):
        if self.__cuenta actual:
            print("1. Consultar saldo")
            print("2. Depositar")
            print("3- Retirar")
            print("4. Transferir")
            print("5. Salir")
            print("-"*50)
            opcion input("Elija una opcion: ")
            return opcion
        else:
            print("No hay usuario autorizado")
            return none
         
    def depositar(self, cantidad):
        if self.__cuenta_actual:
            self.__cuenta_actual.deposito(cantidad)
    
        