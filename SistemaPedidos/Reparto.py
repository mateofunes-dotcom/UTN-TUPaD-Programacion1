class Reparto:
    def __init__(self,fecha):
        self.fecha = fecha
        self.pedidos = []
        self.totalReparto = 0

    def actualizar_total(self):
        self.totalReparto = 0
        for pedidos in self.pedidos:
            self.totalReparto += pedidos.totalpedido



    def agregar_pedidos(self,pedido):
        self.pedidos.append(pedido)
        self.actualizar_total()
        



        