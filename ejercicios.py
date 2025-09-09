#ejercicio 1

frutas = ["manzana", "banana", "naranja"]

print(frutas)

for fruta in frutas:
    print(fruta)

frutas = ("manzana", "banana", "naranja")


#ejercicio 2

print(frutas)

for fruta in frutas:
    print(fruta)

#ejercicio 3

frutas = ["manzana", "banana", "naranja"]

print("0:", frutas[0])
print("1:", frutas[1])
print("2:", frutas[2])

#ejercicio 4

frutas = ["manzana", "banana", "naranja", "pera", "limon"]

print("1:", frutas[-2])

#ejercicio 5

frutas = ["manzana", "banana", "naranja", "pera", "limon"]

for i in range(len(frutas)):
  print(frutas[i])

#ejercicio 6


frutas = ["manzana", "banana", "naranja", "pera", "limon"]

for frutas in frutas:
  print(frutas)

#ejercicio 7

edades = [20, 41, 6, 18, 23]

indice = 0

while indice < len (edades):
  print(edades[indice])
  indice += 2

#ejercicio 8

edades = [20, 41, 6, 18, 23]
edades.append(12)
edades.append(22)
edades.append("Edwin")

indice = 0

while indice < len (edades):
  print(edades[indice])
  indice += 1

  #ejercicio 9

  numeros = []

numeros = numeros + [10, 8, 4]

print(numeros)

