catálogo = [
    ["Camiseta", "Ropa", 70000],
    ["Manzana", "Frutas", 2500],
    ["Xbox", "Consola de videjuegos", 1850000],
    ["Celular", "Tecnologia", 400000],
    ["Zapatillas", "Ropa", 130000],
    ["Fútbol", "Deportes", 400000]
]

def valor_total (categoria, valor):
    if categoria == "Ropa" and valor > 129000: 
        valor_total = valor - (valor * 0.15) 
    else: 
        valor_total = valor 
        
    return valor_total

 
for productos in catálogo:
    nombre = productos[0]
    categoria = productos[1]
    precio = productos[2]
    
    precio_descuento = valor_total(categoria, precio)
    
    print(f"Producto: {nombre}, Categoria: {categoria}, Precio Original: {precio}, Precio Final: {precio_descuento}")