# Hacer un programa que pida un caracter e indique si es una boca o no

caracter = input("Digite un caracter: ").lower()  # para mayusculas
# caracter = caracter.lower()
# caracter = caracter.upper()

if caracter == "a" or caracter == "b" or caracter == "c" or caracter == "d" or caracter == "e":
    print("Es Una vocal")
else:
    print("No es una vocal")
