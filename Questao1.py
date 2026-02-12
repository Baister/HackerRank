#A questão era que imprimisse um número em formato de stirng

n = int(input("Digite um número: "))
numbers = list()

for i in range(n):
    i = str(i+1)
    print(i,end="")
    