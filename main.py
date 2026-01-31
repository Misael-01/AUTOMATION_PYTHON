#importamos librerias necesarias
import os
import sys 
import pandas as pd
from src.excel_loader import cargar_excels
from src.processor import procesar_datos

#--- CONFIGURACIÓN DE RUTAS ROBUSTAS ---
#esta lógica permite que el script sepa dónde está
#ya sea corriendo en VS Code o como .exe compilado

if getattr(sys,'frozen',False):
    #Si es un ejecutable compilado (PyInstaller)
    BASE_DIR = os.path.dirname(sys.executable)
else:
    #si es un script normal en Python
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))

INPUT_DIR = os.path.join(BASE_DIR,'data_input')
OUTPUT_DIR = os.path.join(BASE_DIR,'data_output')

#---------------------------------------------------

def main():
    print("---INICIANDO AUTOMATIZACIÓN PYME ---")
    print(f"Directorio base detectado: {BASE_DIR}")

    #carga 1
    raw_data = cargar_excels(INPUT_DIR)

    #2. proceso
    if raw_data is not None:
        data_limpia, resumen = procesar_datos(raw_data)

        #3.reporte
        #Aseguramos que la carpeta output exista

        os.makedirs(OUTPUT_DIR,exist_ok=True)

        output_file = os.path.join(OUTPUT_DIR,'Reporte_Final_Gerencia.xlsx')

        try:
            with pd.ExcelWriter(output_file,engine='openpyxl') as writer:
                #Hoja 1
                resumen.to_excel(writer,sheet_name = 'Resumen Ejecutivo',index=False)

                #Hoja 2
                data_limpia.to_excel(writer,sheet_name='Detalle Completo',index=False)

            print (f"\n EXITO: Reporte generado en : {output_file}")
            print(f"Venta total Identificada: ${resumen['Monto'].sum():,.2f}")



        except Exception as e:
            print(f"Error guardando el archivo: {e}")
            print(f"Tip: Cierra el archivo de Excel si lo tiene abierto")
    else:
        print("No se pudo completar el proceso (no hay datos o error de lectura ).")
        print(f"Tip: Cierre el archivo Excel si lo tiene abierto")
if __name__ == "__main__":
    main()






