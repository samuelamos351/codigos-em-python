#solicite ao usuario a quantidade de salario minimos que tem em seu salario 
salarioM = float(input("Digite o valor do salário minimo: "))
salarioU = float(input("Digite o valor do salário que o usuário recebe: "))
#calcule a quantidade
quantidade = salarioM / salarioU
#exiba o resultado
print(f"você recebe {quantidade:.2f} salarios minimos")