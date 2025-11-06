#Con esto importamos la librerias necesarios para trabajar con excel.
import pandas as pd 
import openpyxl
#Con esta funcion vamos a cargar el archivo de excel en la variable df
df = pd.read_excel(r"C:\Users\Usuario\Documents\Bernabé curso IA\Analisis exploratorio de datos.xlsx")
#Con esta linea imprimimos la tabla o datos que hemos cargado previamente en df
print (df)
#Con esta linea vemos que podemos elegir la columna que queremos imprimir en especifico, ["Vendedor"]
print(df["Vendedor"])
print (df.sort_values(by="Unidades" , ascending=True))
print (df["Unidades"].mean())


