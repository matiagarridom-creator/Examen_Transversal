from typing import Dict, List

def leer_opcion() -> int:
    while True:
        try:
            val = input("Ingrese opción: ")
            opc = int(val)
            if 1 <= opc <= 6:
                return opc
            print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe seleccionar una opción válida")

def asientos_origen(origen: str, recs: Dict[str, List], vts: Dict[str, List]) -> None:
    tot = 0
    orig_clean = origen.strip().upper()
    for k, v in recs.items():
        if v[0].upper() == orig_clean:
            tot += vts.get(k, [0, 0])[1]
    print(f"El total de asientos disponibles es: {tot}")

def busqueda_precio(p_min: int, p_max: int, recs: Dict[str, List], vts: Dict[str, List]) -> None:
    res: List[str] = []
    for k, v in vts.items():
        if p_min <= v[0] <= p_max and v[1] > 0:
            if k in recs:
                res.append(f"{recs[k][0]}-{recs[k][1]}--{k}")
    if res:
        res.sort()
        print(f"Los recorridos encontrados son: {res}")
    else:
        print("No hay recorridos en ese rango de precios.")

def buscar_codigo(codigo: str, vts: Dict[str, List]) -> bool:
    c = codigo.strip().upper()
    return any(k.upper() == c for k in vts.keys())

def actualizar_precio(codigo: str, nuevo_precio: int, vts: Dict[str, List]) -> bool:
    c = codigo.strip().upper()
    for k in vts.keys():
        if k.upper() == c:
            vts[k][0] = nuevo_precio
            return True
    return False


def validar_codigo(c: str, recs: Dict[str, List]) -> bool:
    if not c or c.isspace(): return False
    return not any(k.upper() == c.strip().upper() for k in recs.keys())

def validar_origen(o: str) -> bool: return bool(o and not o.isspace())
def validar_destino(d: str) -> bool: return bool(d and not d.isspace())
def validar_distancia(dist: int) -> bool: return dist > 0
def validar_tipo_bus(t: str) -> bool: return t in ['normal', 'semi-cama', 'cama']

def agregar_recorrido(codigo: str, orig: str, dest: str, dist: int, tipo: str, serv: str, wifi: bool, precio: int, asientos: int, recs: Dict[str, List], vts: Dict[str, List]) -> bool:
    if not validar_codigo(codigo, recs): return False
    c_up = codigo.strip().upper()
    recs[c_up] = [orig, dest, dist, tipo, serv, wifi]
    vts[c_up] = [precio, asientos]
    return True

def eliminar_recorrido(codigo: str, recs: Dict[str, List], vts: Dict[str, List]) -> bool:
    c = codigo.strip().upper()
    target = next((k for k in vts.keys() if k.upper() == c), None)
    if target:
        del recs[target]
        del vts[target]
        return True
    return False

def main() -> None:
    recorridos: Dict[str, List] = {
        'R001': ['Santiago', 'Valparaiso', 120, 'normal', 'dia', True],
        'R002': ['Santiago', 'Concepción', 500, 'cama', 'noche', True],
        'R003': ['La Serena', 'Coquimbo', 15, 'normal', 'dia', False]
    }
    venta: Dict[str, List] = {
        'R001': [7990, 20],
        'R002': [25990, 0],
        'R003': [1990, 35]
    }

    while True:
        print("\nMENÚ PRINCIPAL\n1. Asientos por ciudad de origen\n2. Búsqueda de recorridos por rango de precio\n3. Actualizar precio de recorrido\n4. Agregar recorrido\n5. Eliminar recorrido\n6. Salir")
        opc = leer_opcion()
        if opc == 1:
            asientos_origen(input("Ingrese ciudad de origen a consultar: "), recorridos, venta)
        elif opc == 2:
            while True:
                try:
                    pm = int(input("Ingrese precio mínimo: "))
                    px = int(input("Ingrese precio máximo: "))
                    break
                except ValueError: print("Debe ingresar valores enteros")
            busqueda_precio(pm, px, recorridos, venta)
        elif opc == 3:
            while True:
                cd = input("Ingrese código del recorrido: ")
                try:
                    np = int(input("Ingrese nuevo precio: "))
                    if np > 0:
                        if actualizar_precio(cd, np, venta): print("Precio actualizado")
                        else: print("El código no existe")
                    else: print("Debe ser mayor que cero.")
                except ValueError: print("Debe ingresar valores enteros")
                if input("¿Desea actualizar otro precio (s/n)?: ").strip().lower() != 's': break
        elif opc == 4:
            c = input("Ingrese código: ")
            o = input("Ingrese origen: ")
            d = input("Ingrese destino: ")
            try: di = int(input("Ingrese distancia: "))
            except ValueError: di = -1
            t = input("Tipo (normal/semi-cama/cama): ").strip().lower()
            s = input("Servicio (dia/noche): ").strip().lower()
            w_in = input("WiFi (s/n): ").strip().lower()
            try: pr = int(input("Precio: ")); asnt = int(input("Asientos: "))
            except ValueError: pr, asnt = -1, -1
            
            if (validar_codigo(c, recorridos) and validar_origen(o) and validar_destino(d) and 
                validar_distancia(di) and validar_tipo_bus(t) and s in ['dia','noche'] and w_in in ['s','n'] and pr > 0 and asnt >= 0):
                if agregar_recorrido(c, o, d, di, t, s, w_in=='s', pr, asnt, recorridos, venta): print("Recorrido agregado")
                else: print("El código ya existe")
            else: print("Datos inválidos.")
        elif opc == 5:
            if eliminar_recorrido(input("Ingrese código: "), recorridos, venta): print("Recorrido eliminado")
            else: print("El código no existe")
        elif opc == 6:
            print("Programa finalizado.")
            break

if __name__ == '__main__':
    main()