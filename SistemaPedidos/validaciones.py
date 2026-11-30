def validar_nombre_cliente(mensaje):
    while True:
        dato = input(mensaje).strip()#.strip()para los espacios
        tiene_numero = False
        for letra in dato:
             if  letra.isdigit():
                tiene_numero = True
        if dato == "":
            print("El dato no puede quedar vacío.")
        elif tiene_numero:
            print("Error: no puede contener números.")
        else:
            return dato
def validar_texto(mensaje):
    while True:
        dato = input(mensaje).strip()
        if dato != "":
            return dato      
        else:
            print("El dato no puede quedar vacío.")

def validar_cuit(mensaje):
                while True:
                    cuit = input(mensaje)
                    if not cuit.isdigit():
                        print("El CUIT debe contener solamente números.")

                    elif len(cuit)!=11:
                        print("El CUIT debe contener 11 números.")

                    else:
                        return cuit
                    
def validar_entero(mensaje):
    while True:
        dato = input(mensaje).strip()

        if dato.isdigit():
            numero = int(dato)

            if numero > 0:
                return numero

        print("Ingrese un número entero mayor a cero.")

        
def validar_si_no(mensaje):
    while True:
        dato = input(mensaje).strip().lower()

        if dato == "si" or dato == "no":
            return dato
        else:
            print("Error: debe ingresar si o no.")