from src.descuentos import calcular_precio_final

def test_descuento_0():
    assert calcular_precio_final(100, 0) == 100

def test_descuento_20():
    assert calcular_precio_final(100, 20) == 80

def test_descuento_50():
    assert calcular_precio_final(100, 50) == 50