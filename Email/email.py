# primera forma - Verificacion basica por Email, validando
correo = input("Ingrese su correo Electronico: ")
contador = 0

for i in correo:
    if i == "@" or i == ".":
        contador = contador + 1

if contador == 2:
    print("El correo es valido")
else:
    print("El correo es invalido")

# Segunda Forma - Verificacion basica por Email, validando

valido = False
email = input("Ingrese su correo Electronico: ")

for i in range(len(email)):
    if email[i] == "@":
        valido = True

if valido:
    print("El correo es valido")
else:
    print("El correo es invalido")
