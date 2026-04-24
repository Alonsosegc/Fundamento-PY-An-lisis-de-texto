

texto = input("Ingrese el texto que quiera analizar: ")
palabra_detalle = input("Ingrese la palabra que quiera analizar: ").strip()

print("Este texto tiene "+str(len(texto.split()))+" palabra/s ")
print("Este texto tiene "+ str(len(texto))+ " caracteres")
print("La palabra "+ palabra_detalle+" se repite "+str(texto.count(palabra_detalle))+" vez/veces en el texto")