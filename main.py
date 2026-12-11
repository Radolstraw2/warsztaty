print("To jest kalkulator. Jak kalkulator działa każdy widzi")
a = float(input("podaj A: "))
b = float(input("podaj B: "))
operacja = input("Podaj operacje: ")
if operacja == "+":
	print(f"{a} + {b} = {a+b}")
elif operacja == "-":
	print(f"{a}- {b} = {a-b}")
elif operacja == "*":
	print(f"{a} * {b} = {a*b}")
elif operacja == "/":
		if b == 0:
			print("Operajca niemozliwa")
        print(f"{a} / {b} = {a/b}")
	if b == 0:
		print("Dzielenie niemożliwe")
		exit()
  print(f"{a} / {b} = {a/b}")
