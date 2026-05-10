import sys 
inventario = {
    "MED001": {"nombre": "Paracetamol 500mg",  "precio": 890,  "stock": 50, "requiere_receta": False, "categoria": "Analgésico"},
    "MED002": {"nombre": "Ibuprofeno 400mg",   "precio": 1200, "stock": 30, "requiere_receta": False, "categoria": "Antiinflamatorio"},
    "MED003": {"nombre": "Amoxicilina 500mg",  "precio": 3500, "stock": 15, "requiere_receta": True, "categoria": "Antibiótico"},
    "MED004": {"nombre": "Loratadina 10mg",    "precio": 2100, "stock": 25, "requiere_receta": False, "categoria": "Antihistamínico"},
    "MED005": {"nombre": "Omeprazol 20mg",     "precio": 4200, "stock": 20, "requiere_receta": True, "categoria": "Gastroprotector"},
}

categorías = ("Analgésico", "Antiinflamatorio", "Antibiótico", "Antihistamínico", "Gastroprotector") 
campos = ["nombre", "precio", "stock"]

print("Eres el gerente y único trabajador de una pequeña farmacia ubicada cerca del Jumbo y Sodimac de Elisa Correa.") 
while True:
    menu = input("¿Estás listo para iniciar tu jornada laboral?\n>").lower().replace("í", "i")
    if menu in ["si", "s"]:
        print("Tienes varias opciones que hacer a continuación.")
        while True:
            try:
                menumber = int(input("1.-Comprobar el stock.\n2.-Abastecer medicamentos.\n3.-Comprar medicamentos nuevos.\n4.-Ir al mostrador para vender.\n5.-Finalizar el asunto\n>"))
                if menumber == 1: # Comprobar el stock (Funcional)
                    for codigo, datos in inventario.items():
                        print(f"{codigo} (codigo de búsqueda) | {datos['nombre']} | {datos['categoria']} | Precio: ${datos['precio']} | Stock: {datos['stock']} | Receta: {datos['requiere_receta']}")
                elif menumber == 2: # Abastecer medicamentos (Funcional)
                    while True:
                        codigo = input("Ingresa el código del medicamento a abastecer: ").upper()
                        if codigo in inventario:
                            break
                        else:
                            print("Ese código... Simplemente no existe")
                    while True:
                        try:
                            cantidad = int(input(f"¿Cuántas unidades agregas al stock de {inventario[codigo]['nombre']}? "))
                            break
                        except ValueError:
                            print("Debe ser un número.")
                    inventario[codigo]["stock"] += cantidad
                elif menumber == 3: # Comprar medicamentos (Funcional)
                    nuevo = {}
                    for campo in campos:
                        while True:
                            try:
                                valor = input(f"Ingresa el {campo}: ")
                                if campo in ["precio", "stock"]:
                                    valor = int(valor)
                                break
                            except ValueError:
                                print(f"El {campo} debe ser un número")
                        nuevo[campo] = valor
                    print(f"Categorías disponibles: {categorías}")
                    while True:
                        categoría = input("Ingresa la categoría del medicamento: ").strip()
                        if categoría in categorías:
                            break
                        else:
                            print("Categoría no válida. Elige una de la lista.")
                    nuevo["categoria"] = categoría
                    receta = input("¿Requiere receta? (si/no): ").lower() in ["si", "sí", "s"]
                    nuevo["requiere_receta"] = receta
                    numero_max = max(int(c[3:]) for c in inventario.keys())
                    codigo = f"MED{numero_max + 1:03d}"
                    inventario[codigo] = nuevo
                    print(f"Medicamento registrado como {codigo}") 
                elif menumber == 4: # Ir al mostrador para vender (Funcional)
                    print("Has llegado hasta el mostrador.")
                    while True:
                        person = input("...\n...\n...\nLuego de esperar, ¿Alguien ha llegado a comprar? (S/N)").lower().replace("í", "i")
                        if person in ["si", "s"]:
                            print("\n--- Medicamentos disponibles ---")
                            for codigo, datos in inventario.items():
                                print(f"{codigo} (codigo de búsqueda) | {datos['nombre']} | {datos['categoria']} | Precio: ${datos['precio']} | Stock: {datos['stock']} | Receta: {datos['requiere_receta']}")
                            while True:
                                codigo_venta = input("\n¿Qué medicamento desea comprar? (Ingresa el código): ").upper()
                                if codigo_venta in inventario:
                                    break
                                else:
                                    print("Ese código no existe. Intenta de nuevo.")
                            med = inventario[codigo_venta]   
                            if med["requiere_receta"]:
                                receta = input(f"{med['nombre']} requiere receta. ¿El cliente la tiene? (S/N) ").lower().replace("í", "i")
                                if receta not in ["si", "s"]:
                                    print("Sin receta no se puede vender. ¡Lo siento!")
                                    break
                            if med["stock"] == 0:
                                print(f"Lo sentimos, no hay stock de {med['nombre']}.")
                                break
                            while True:
                                try:
                                    cantidad_venta = int(input(f"¿Cuántas unidades de {med['nombre']} desea? (Stock disponible: {med['stock']}) "))
                                    if cantidad_venta <= 0:
                                        print("Debe ser al menos 1.")
                                    elif cantidad_venta > med["stock"]:                   
                                        print(f"No hay suficiente stock. Máximo disponible: {med['stock']}")
                                    else:
                                        break
                                except ValueError:
                                    print("Debe ser un número.")
                            med["stock"] -= cantidad_venta
                            total = med["precio"] * cantidad_venta
                            print(f"\n¡Venta realizada! {cantidad_venta}x {med['nombre']} — Total: ${total}")
                            print(f"Stock restante: {med['stock']}")
                            break
                        elif person in ["no", "n"]:
                            print("Bien. Esperemos un poco más")
                        else:
                            print("¿Qué...? La próxima vez introduce una ")
                elif menumber == 5: # Finalizar (Funcional)
                    print("Ha sido un día largo, es momento de irse a casa.")
                    sys.exit() # sys.exit() es un salvavidas absoluto ah
                else:
                    print("Elije una de las cuatro opciones.")
            except ValueError:
                print("La elección debe ser uno de los cuatro números elegidos.")
    elif menu in ["no", "n"]:
        print("¿Seguro...? Bien. Tómate un día de descanso")
        break
    else:
        print("Por favor... Coloque SÍ o NO")