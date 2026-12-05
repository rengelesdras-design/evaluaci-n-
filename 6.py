nombre=input("ingresar nombre ")
limite_abono=30
caja=0
if caja<limite_abono:
	abono=int(input("cuanto deceas abonar"))
	caja=caja+abono
	print(f"abonado:{caja}/90")
	vuelto=caja-limite_abono
	print("total recibido")
print(f"total abonado:{caja}vuelto:{vuelto}")
print("ALUMNO SOLVRNTE")