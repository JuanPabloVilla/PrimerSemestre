#Polimorfismo Crea clase pago con metodo realizar() pagoefectivo y pagotarjeta implementan realizar() Usa polimorfismo para llamarlo

class pago:
    def realizar(self):
        pass

class pagoefectivo(pago):
    def realizar(self):
        print("Pago en efectivo")

class pagotarjeta(pago):
    def realiza(sef):
        print("Pago en tarjeta")

pagos= [pagoefectivo(),pagotarjeta()]
for i in pagos:
    i.realizar()