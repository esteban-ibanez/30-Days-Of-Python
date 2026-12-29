#Ejercicios del nivel 2.

edades = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]
edades.sort(reverse = True)
print(f'Edad maxima {edades[0]}, Edad minima: {edades[len(edades)-1]}')

edades.append(26)
edades.append(19)
print(edades)

numero_estudiantes = len(edades)
if numero_estudiantes % 2 == 0:
    suma_elementos_medio = edades[numero_estudiantes//2 -1] + edades[numero_estudiantes//2]
    promedio = suma_elementos_medio // 2
    print('Promedio de los elmentos del medio: {}'.format(promedio))
else:
    mediana = numero_estudiantes // 2
    print('Mediana: {}'.format(mediana))
    
    
suma_edades = 0 
for edad in edades:
    suma_edades += edad
print(f'Media: {suma_edades//numero_estudiantes}')
    
    
