#importamos librerias
import pandas as pd
import glob
import os


def cargar_excels(directorio):
    """Busca todos los .xlsx en el directorio y retorna un solo dataframe"""
    #usamos os.path.join para que funcione en windows y mac
    patron = os.path.join(directorio, "*.xlsx")
    archivos = glob.glob(patron)

    if not archivos:
        print(f"No se encontraron archivos de excel en directorio: {directorio} ")
        return None
    print(f"Encontrados: {len(archivos)} archivos. Procesando...")

    dfs=[]
    for archivo in archivos:
        try:
            df = pd.read_excel(archivo)
            #agregamos columna de origen para saber de qué archivo vino
            df['archivo_Origen'] = os.path.basename(archivo)
            dfs.append(df)
        except Exception as e:
            print(f"Error leyendo : {archivo}: {e}")
    if dfs:
        return pd.concat(dfs, ignore_index=True)
    return None
