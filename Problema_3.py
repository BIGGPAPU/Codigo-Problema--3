# Brayan Camilo Cruz Serrano 
# Grupo: 213022_1132
# Ingenieria electronica 
# Autoria propia 

def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Calcula cuántas unidades deben pedirse según el stock actual y el mínimo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

    
def mostrar_reporte_reabastecimiento(inventario):
    """Recorre la matriz de inventario y muestra qué y cuánto pedir."""
    print("=== REPORTE DE REABASTECIMIENTO DE INVENTARIO ===")
    for articulo in inventario:


        # Desempaquetamos cada fila según el formato del Problema 3:
        # Teniendo en cuenta el enunciado, el código, Nombre, Stock actual, Stock mínimo requerido
        _codigo, nombre, stock_actual, stock_minimo = articulo
        cantidad_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"Artículo: {nombre} | Cantidad a pedir: {cantidad_pedir}")

def main():

    # 5 artículos cumpliendo el requisito del Problema 3

    inventario = [
        ["Articulo-1", "Camisetas", 15, 30],
        ["Articulo-2", "zapatillas", 120, 100],
        ["Articulo-3", "Gorras", 8, 20],
        ["Articulo-4", "ChaquetaS", 10, 10],
        ["Articulo-5", "Perfumes", 3, 12],
    ]

    mostrar_reporte_reabastecimiento(inventario)

if __name__ == "__main__":
    main()
