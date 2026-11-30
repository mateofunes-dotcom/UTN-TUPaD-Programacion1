from Articulo import Articulo
from PedidoDetalle import PedidoDetalle
from Pedido import Pedido
from Reparto import Reparto
from validaciones import validar_nombre_cliente, validar_cuit, validar_entero, validar_texto, validar_si_no


class CrearReparto:
    def main(self):
        articulosDisponibles = []
        with open("productos.txt", "r", encoding="cp1252") as archivo:
            archivo.readline()  # saltea la cabecera
            for linea in archivo:
                linea = linea.strip()
                if linea == "":  # saltea lineas vacias
                    continue
                datos = linea.split("\t")  # por tabulaciones
                # datos = linea.split(",")  # por coma

                if len(datos) < 5:  # saltea lineas incompletas
                    continue

                articulo = Articulo(
                    int(datos[0]),
                    datos[1],
                    datos[2],
                    datos[3],
                    float(datos[4])
                )

                articulosDisponibles.append(articulo)
        clientes = {
            "20345678901": "Carlos Pérez",
            "20123456789": "María López",
            "27345678902": "Distribuidora Norte",
            "20456789012": "Juan González"
            }
        fecha = validar_texto("Ingrese fecha de reparto: ")
        self.reparto = Reparto(fecha)
        while True:
            Cuit=validar_cuit("Ingrese su cuit: ")
            if Cuit in clientes:
                nombreCliente = clientes[Cuit]
            else:
                nombreCliente=validar_nombre_cliente("Ingrese nombre del cliente: ")
                clientes[Cuit]=nombreCliente
            numeroPedido = validar_entero("Ingresa el numero de su pedido: ")
            pedido = Pedido(nombreCliente,numeroPedido)
            while True:
                Codigo = validar_entero("Ingrese el codigo del articulo: ")
                articulo_encontrado = False
                for articulo in articulosDisponibles:
                    if articulo.codigo == Codigo:
                        articulo_encontrado = True
                        cantidad = validar_entero("Ingrese la cantidad que desea llevar: ")
                        detalle = PedidoDetalle(cantidad, articulo)
                        pedido.agregar_detalle(detalle)
                        break
                if not articulo_encontrado:
                    print("Error: no se encontro un articulo con ese codigo.")
                salir = validar_si_no("¿Desea salir de la carga de articulos? (si/no): ")
                if salir == "si":
                    break
            self.reparto.agregar_pedidos(pedido)
            salir_pedido =validar_si_no("¿Desea salir de la carga de pedidos? (si/no): ")
            if salir_pedido == "si":
                break
        print(f"Fecha de reparto: {self.reparto.fecha}")
        for repartos in self.reparto.pedidos:
            print(repartos.nombreCliente)
            print(repartos.numeroPedido)
            print(repartos.totalpedido)
        print(f"Total del reparto: {self.reparto.totalReparto}")

if __name__ == "__main__":
    app = CrearReparto()
    app.main()

        