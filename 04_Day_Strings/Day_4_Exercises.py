print('---\tEJERCICIO 1\t---')
ejercicio_1 = ['Thirty', 'Days', 'Of', 'Python']
resultado = ' '.join(ejercicio_1)
print(f'{resultado}\n')

print('---\tEJERCICIO 13\t---')
cadena_13 = 'Coding For All'
print(cadena_13.split(' '))
print('\n')

print('---\tEJERCICIO 18\t---')
cadena_18 = 'Python For Everyone'
acronimo = cadena_18[0] + cadena_18[7] + cadena_18[11]
print(acronimo)
print('\n')

print('---\tEJERCICIO 25\t---')
cadena_25 = 'You cannot end a sentence with because because because is a conjunction'
inicio = cadena_25.find('because because because')
fin = inicio + len('because because because')
print((cadena_25[:inicio] + cadena_25[fin:]).replace('  ', ' ').strip())
print('\n')

print('---\tEJERCICIO 34\t---')
print('Name\tAge\tCountry\tCity\nEsteban\t19\tEspaña\tSevilla')


