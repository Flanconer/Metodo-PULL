# Método Pull - Producción bajo demanda
class SistemaPull:
    def __init__(self, inventario_inicial=2):
        self.inventario = inventario_inicial  # productos en almacén al inicio

    def recibir_pedido(self, cantidad: int):
        print(f"\nCliente solicita {cantidad} productos.")
        if cantidad <= self.inventario:
            print("Hay suficiente inventario. Entregando pedido...")
            self.inventario -= cantidad
        else:
            falta = cantidad - self.inventario
            print(f"No hay suficiente. Faltan {falta} unidades.")
            print("Produciendo lo necesario...")
            self.producir(falta)
            # tras producir lo faltante, ahora sí se puede atender el pedido
            self.inventario -= cantidad
        print(f"Pedido entregado. Inventario actual: {self.inventario}")

    def producir(self, cantidad: int):
        print(f"Fabricando {cantidad} unidades...")
        self.inventario += cantidad
        print("Producción completada.")


# --- Simulación del sistema Pull ---
if __name__ == "__main__":
    sistema = SistemaPull()
    # Llegan pedidos de clientes
    sistema.recibir_pedido(1)
    sistema.recibir_pedido(3)
    sistema.recibir_pedido(2)
