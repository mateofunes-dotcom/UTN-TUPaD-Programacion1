
class RemitoVentaDetalle:

    def __init__(self, cantidad, articulo):
        self.cantidad = cantidad
        self.articulo = articulo
        self.subtotal = cantidad * articulo.precioVenta
