# Programa Calculadora com IF-ELIF-ELISE
# 10/03/2026



op=input("Digite 1-SOMA, 2-SUBTRAÇÃO, 3-MULTIPLICAÇÃO, 4-DIVISÃO, 5-POTENCIAÇÃO, 6-RADIAÇÃO")
op=int(op)

a = input("Entre com o 1º número")
a = int(a)

b = input("Entre com o 2º número")
b = int(b)

if (op == 1):
    print(a + b)  
else:
    print(a - b)
input()

