print("inicio de proyecto")
nombre = input("ingrese su nombre: ")
edad = int(input("ingrese su edad: "))
print("Hola", nombre)
print("Tu edad es:", edad)

if edad >= 18:
    print("Eres mayor de edad")
else:    
    print("Eres menor de edad")

for i in range(3):
    print("Bienvenido al sistema", nombre)