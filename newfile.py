Nombre=input("cuál es tu nombre")
edad=int(input("cual es tu edad"))
monto_pagar=int(input("cual es el monto"))
if edad<18 or monto_pagar>=60:
 descuento=monto_pagar * 0,19
 monto_final=monto_pagar-decuento
 print(f"felicidades:{nombre}")