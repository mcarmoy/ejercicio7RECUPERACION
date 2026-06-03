def calcular_precio_final(precio, descuento):
    """
    Calcula el precio final aplicando un descuento

    Args:
        precio: precio original del producto
        descuento: porcentaje de descuento (0-100)
    
    Returns: 
        precio final después del descuento
    """
    return precio - (precio * (descuento/100))

if __name__ == '__main__':
    print(calcular_precio_final(100,20))