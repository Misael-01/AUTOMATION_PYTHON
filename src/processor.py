import pandas as pd

def procesar_datos (df_consolidado):
    """Limpia datos y genera tabla pivote de resumen"""
    if df_consolidado is None or df_consolidado.empty:
        return None,None
    
    ##LIMPIEZA DE ROBUSTEZ 
    df_consolidado.columns =df_consolidado.columns.str.strip().str.title()
    #limpieza básica
    #convertimos monto a numérico por si acaso viene como texto
    

    #logica de negocio: ¿Cuanto vendio de cada producto?
    #agrupación por producto y suma de cantidad y monto
    #resumen_productos = df_consolidado.groupby('Producto')[['Cantidad','Monto']].sum().reset_index()
    print(f"Columnas encontradas: {list(df_consolidado.columns)}")

    if 'Monto' not in df_consolidado.columns:
        print("ERROR CRITICO : No se encontró columna 'Monto' en el Excel.")
        print(" -> Posibles nombres encontrados: ", list(df_consolidado.columns))
        return None, None
    
    #-----------------------------------------
    #ordenamos de mayor a menor venta

    #limpieza básica
    df_consolidado['Monto'] = pd.to_numeric(df_consolidado['Monto'],errors='coerce').fillna(0)
    
    if 'Cantidad' not in df_consolidado.columns:
        df_consolidado['Cantidad'] = 1

    resumen_productos = df_consolidado.groupby('Producto')[['Cantidad','Monto']].sum().reset_index()
    #ordenamos de mayor a menor venta
    resumen_productos = resumen_productos.sort_values(by='Monto',ascending=False)


    return df_consolidado,resumen_productos