import csv

class Cliente:
    def __init__(self, id_cliente: str, nombre: str, email: str, ciudad: str, edad: int):
        self._id = id_cliente
        self._nombre = nombre
        self._email = email
        self._ciudad = ciudad
        self._edad = edad

    @property
    def id(self) -> str: return self._id
    @property
    def nombre(self) -> str: return self._nombre
    @property
    def email(self) -> str: return self._email
    @property
    def ciudad(self) -> str: return self._ciudad
    @property
    def edad(self) -> int: return self._edad

class GestorCSV:
    def cargar_datos(self, ruta_archivo: str):
        clientes_validos = []
        conteo_errores = 0
        try:
            with open(ruta_archivo, mode='r', encoding='utf-8') as archivo:
                lector = csv.reader(archivo)
                for num_linea, fila in enumerate(lector, start=1):
                    if len(fila) != 5:
                        print(f"[LOG] Línea {num_linea}: Error de formato.")
                        conteo_errores += 1
                        continue
                    id_cliente, nombre, email, ciudad, edad_str = fila
                    if not id_cliente.strip() or not nombre.strip() or not email.strip() or not ciudad.strip():
                        print(f"[LOG] Línea {num_linea}: Campos vacíos.")
                        conteo_errores += 1
                        continue
                    try:
                        edad = int(edad_str)
                    except ValueError:
                        print(f"[LOG] Línea {num_linea}: Edad inválida.")
                        conteo_errores += 1
                        continue
                    nuevo_cliente = Cliente(id_cliente.strip(), nombre.strip(), email.strip(), ciudad.strip(), edad)
                    clientes_validos.append(nuevo_cliente)
        except FileNotFoundError:
            print(f"[Error]: Archivo no encontrado.")
        return clientes_validos, conteo_errores

class SistemaClientes:
    def __init__(self):
        self._lista_clientes = []
        self._clientes_invalidos = 0

    def iniciar_carga(self, ruta_archivo: str, gestor: GestorCSV):
        self._lista_clientes, self._clientes_invalidos = gestor.cargar_datos(ruta_archivo)

    def buscar_por_id(self, id_cliente: str) -> Cliente:
        for cliente in self._lista_clientes:
            if cliente.id == id_cliente: return cliente
        return None

    def listar_por_ciudad(self, ciudad: str) -> list:
        return [c for c in self._lista_clientes if c.ciudad.lower() == ciudad.lower()]

    def listar_ordenado_por_edad(self) -> list:
        return sorted(self._lista_clientes, key=lambda c: c.edad)

    @property
    def lista_clientes(self) -> list: return self._lista_clientes
    @property
    def clientes_invalidos(self) -> int: return self._clientes_invalidos

class InterfazUsuario:
    def __init__(self):
        self._sistema = SistemaClientes()
        self._gestor = GestorCSV()

    def mostrar_menu(self):
        ruta = input("Ingrese el nombre o ruta del archivo CSV (ej: clientes.csv): ")
        self._sistema.iniciar_carga(ruta, self._gestor)
        print(f"Válidos: {len(self._sistema.lista_clientes)} | Inválidos: {self._sistema.clientes_invalidos}")
        while True:
            print("\n1. Buscar ID | 2. Listar Ciudad | 3. Ordenar Edad | 4. Salir")
            opcion = input("Opción: ")
            if opcion == "1":
                cliente = self._sistema.buscar_por_id(input("ID: "))
                if cliente: print(f"Resultado: {cliente.id} - {cliente.nombre} - {cliente.ciudad} - {cliente.edad}")
            elif opcion == "2":
                resultados = self._sistema.listar_por_ciudad(input("Ciudad: "))
                for c in resultados: print(f"{c.id} - {c.nombre} - {c.edad}")
            elif opcion == "3":
                resultados = self._sistema.listar_ordenado_por_edad()
                for c in resultados: print(f"{c.edad} - {c.nombre} - {c.ciudad}")
            elif opcion == "4":
                break

if __name__ == "__main__":
    app = InterfazUsuario()
    app.mostrar_menu()