
from Articulo import Articulo
from RemitoVentaDetalle import RemitoVentaDetalle
from RemitoVenta import RemitoVenta
from RepartoDiario import RepartoDiario
from validaciones import validar_nombre_cliente, validar_cuit, validar_entero, validar_texto
class CrearRepartoDiario:

    def main(self):

        articulosDisponibles = []
       
        archivo = open("C:/Users/mimin/Desktop/programacion/nuevo/Recuperatorio Parcial 2/tab_articulos_venta.txt", "r", encoding="cp1252")
        # Diferentes rutas  encoding="cp1252" para caracteres especiales y ñ
        #encoding="utf-8" 
        archivo.readline() #saltar primera linea

        for linea in archivo:
            datos = linea.strip().split("\t") #por tabulaciones
            #datos = linea.strip().split(",") "por coma"

            articulo = Articulo(
                datos[0],
                datos[1],
                datos[2],
                datos[3],
                float(datos[4])
            )

            articulosDisponibles.append(articulo)

        archivo.close()

        clientesReparto = {
            "20284569875": "Juan Alonso",
            "20157896542": "Emiliano Salas",
            "50258963654": "Pacallcar Autos",
            "27654987456": "Julieta Videla",
            "50335588945": "Todo Auto SRL"
        }

        fecha = validar_texto("Ingrese la fecha del reparto: ")

        reparto = RepartoDiario(fecha)

        seguir = "s"

        while seguir == "s":

            print("\n--- NUEVO REMITO ---")

            cuit = validar_cuit("Ingrese el CUIT del cliente: ")
            
            if cuit in clientesReparto:
                nombreCliente = clientesReparto[cuit]

            else:
                nombreCliente = validar_nombre_cliente("Ingrese el nombre del cliente: ")
                clientesReparto[cuit] = nombreCliente

            numeroRemito = validar_entero("Ingrese el numero de remito: ")

            remito = RemitoVenta(nombreCliente, numeroRemito)

            agregar = "s"

            while agregar == "s":

                codigo = validar_texto("Ingrese el codigo del articulo: ")

                articuloEncontrado = None

                for articulo in articulosDisponibles:

                    if articulo.codigo == codigo:
                        articuloEncontrado = articulo

                if articuloEncontrado == None:
                    print("El código es incorrecto, ingrese nuevamente")

                else:
                    cantidad = validar_entero("Ingrese la cantidad: ")

                    detalle = RemitoVentaDetalle(cantidad, articuloEncontrado)

                    remito.agregar_detalle(detalle)

                    agregar = input("¿Desea agregar otro detalle? (s/n): ").lower()

                    while agregar != "s" and agregar != "n":
                        print("Ingrese s o n.")
                        agregar = input("¿Desea agregar otro detalle? (s/n): ").lower()

            reparto.agregar_remito(remito)

            seguir = input("\n¿Desea agregar otro remito? (s/n): ").lower()

            while seguir != "s" and seguir != "n":
                print("Ingrese s o n.")
                seguir = input("¿Desea agregar otro remito? (s/n): ").lower()

        print("\n========== REPARTO DIARIO ==========")
        print("Fecha:", reparto.fecha)

        for remito in reparto.remitosVenta:

            print("\n---------- REMITO DE VENTA ----------")
            print("Nombre Cliente:", remito.nombreCliente)
            print("Numero Remito:", remito.numeroRemito)

            print("\nCantidad | Codigo | Denominacion | Precio | Subtotal")

            for detalle in remito.detallesRemito:

                print(
                    detalle.cantidad,
                    "|", detalle.articulo.codigo,
                    "|", detalle.articulo.denominacion,
                    "|", detalle.articulo.precioVenta,
                    "|", detalle.subtotal
                )

            print("\nTotal Remito Venta:", remito.totalVenta)

        print("\n====================================")
        print("Monto Total Reparto:", reparto.totalReparto)


programa = CrearRepartoDiario()
programa.main()

