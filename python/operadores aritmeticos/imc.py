# crie um programa de calculo imc, recebendo do usuario os dados de peso e altura 
# #lembrando que imc (peso / (altura²))
# Usaremos para (² potencia) **
nome = input("Digite o seu nome: ")
peso = float(input("Digite o seu peso: "))
altura = float(input("digite a sua altura: "))
imc = (peso / (altura ** 2)) # potencia 
print (f"obrigado {nome}, o seu peso é de {peso} e a sua altura é de {altura}, então o seu imc é; {imc: .2f}") 
 