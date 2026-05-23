# A list comprehension is a concise way to create new list from existing
# iterables instead of creating a traditional milti-line for loop, you
# can condense the entire process into a single line of code inside square brackets.
#
# it is hightly scalable and runs faster
# you can follow this formula: [expresion for value in iterable if confition]

my_original_list = [1, 2, 3, 4, 5,]

my_new_list = [i for i in my_original_list]
print(my_new_list)


# 1. Genera una lista utilizando comprensiÃ³n con los nÃºmeros del 0 al 10.

list1 = [x for x in range(11)]
print(list1)


# 2. Crea una lista utilizando comprensiÃ³n con los cuadrados de los nÃºmeros del 1 al 10.
list2 = [x**2 for x in range(1, 11)]
print(list2)

# 3. Genera una lista utilizando comprensiÃ³n con los nÃºmeros pares del 0 al 20.
list3 = [x for x in range(0, 21) if x % 2 == 0 ]
print(list3)
# 4. Convierte una lista de temperaturas en Celsius a Fahrenheit utilizando comprensiÃ³n.
list5 = [2, 4, 20, 35]

list_Fahrenheit = [(x * 1.80) + 32 for x in list5 ]
print(list_Fahrenheit)
# 5. Crea una lista utilizando comprensiÃ³n con los caracteres de una cadena.
list7 = "mama"
list8= [x for x in list7 ]
print(list8)

# 6. Filtra una lista de palabras y deja solo las que tienen mÃ¡s de 4 letras utilizando comprensiÃ³n.

List10 = ["carro", "casa", "madrid"]
list11 = [x for x in list10 if len(x) > 4 ]
print(list11)

# 7. Aumenta en 5 cada nÃºmero de una lista con comprensiÃ³n usando una funciÃ³n externa.
def sumar_cinco(numero):
	return numero+5

numeros = [10, 11, 24, 89]
new_list =[sumar_cinco(x) for x in numeros]
# 8. Crea una lista de booleanos que indique si cada nÃºmero es mayor que 10 utilizando comprensiÃ³n.

mis_numeros = [3, 4,5,6,7]

boolea_list = [x > 10 for x in mis_numeros]
print(boolea_list)

# 9. Multiplica solo los nÃºmeros impares por 3 en una lista utilizando comprensiÃ³n.

impares = [3, 2, 7, 10, 11]

new_list = [x*3 if x % 2 != 0 else x for x in impares ]
print(new_list)

# 10. Usa comprensiÃ³n de listas anidada para generar una matriz 3x3 con nÃºmeros del 1 al 9.
