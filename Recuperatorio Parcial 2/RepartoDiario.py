
class RepartoDiario:

    def __init__(self, fecha):
        self.fecha = fecha
        self.remitosVenta = []
        self.totalReparto = 0

    def agregar_remito(self, remito):
        self.remitosVenta.append(remito)
        self.totalReparto += remito.totalVenta
