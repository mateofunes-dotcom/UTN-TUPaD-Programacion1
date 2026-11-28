
class RemitoVenta:

    def __init__(self, nombreCliente, numeroRemito):
        self.nombreCliente = nombreCliente
        self.numeroRemito = numeroRemito
        self.detallesRemito = []
        self.totalVenta = 0

    def agregar_detalle(self, detalle):
        self.detallesRemito.append(detalle)
        self.totalVenta += detalle.subtotal
