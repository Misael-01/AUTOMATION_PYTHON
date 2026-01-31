import pandas as pd
import random
import os

#configuracion
nombres_archivos = ['ventas_Juan.xlsx','ventas_Maria.xlsx','ventas_Pedro.xlsx']
productos = ['Aceite 3W30', 'Filtro Aire','Bujias NGX','Pastillas Frenos','Anticongelante']

#Rutas inteligentes
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

ruta_input = os.path.join(BASE_DIR, 'data_input')

#funcion para generar datos
def generar_datos():
    os.makedirs(ruta_input,exist_ok=True)
    
    print("Generando archivos de prueba...")

    for archivo in nombres_archivos:
        data=[]
        #generar entre 10 y 20 ventas por vendedor
        for _ in range (random.randint(10,20)):
            venta = {
                'fecha':pd.Timestamp('2023-10-01') + pd.Timedelta(days=random.randint(0,30)),
                'vendedor': archivo.replace('ventas_','').replace('.xlsx',''),
                'Producto': random.choice(productos),
                'Cantidad': random.randint(1,5),
                'Monto': round(random.uniform(150.0,1500.0),2)
            }
            data.append(venta)
    #crear Dataframe y guardar en Excel
    df = pd.DataFrame(data)
    path_final = os.path.join(ruta_input,archivo)
    df.to_excel(path_final,index=False)
    print(f" -> Creado: {path_final}")

print ("Datos de prueba listos en la carpeta 'data_input'.")

if __name__ == "__main__":
    generar_datos()


