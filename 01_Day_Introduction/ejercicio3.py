#Distancia euclidea entre dos puntos:

(a,b) = map(float,input("Introduce un punto (x,y): ").split(","))
(c,d) = map(float,input("Introduce otro punto (x,y): ").split(","))

print(f"Distancia euclídea entre ambos puntos: {(((a-c)**2 + (b-c)**2)**0.5)}")