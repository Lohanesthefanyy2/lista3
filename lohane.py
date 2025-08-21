peso = float(input("insira seu peso: "))
altura = float(input("insira a altura: "))
imc = peso / altura ** 2
if imc <= 18.5:
    print(f"{imc}você está abaixo do peso")
elif imc >= 18.5 and 24.9 :
    print(f"{imc}peso normal")

