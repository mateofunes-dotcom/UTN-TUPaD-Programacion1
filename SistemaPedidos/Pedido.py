
class Pedido:
    def __init__(self,nombreCliente,numeroPedido):
        self.nombreCliente = nombreCliente
        self.numeroPedido = numeroPedido
        self.detallePedido = []
        self.totalpedido = 0

    def calcular_total(self):
        self.totalpedido= 0
        for detalle in self.detallePedido:
            self.totalpedido += detalle.subtotal
                  
    def agregar_detalle(self,detalle):
        self.detallePedido.append(detalle)
        self.calcular_total()

       
       
        