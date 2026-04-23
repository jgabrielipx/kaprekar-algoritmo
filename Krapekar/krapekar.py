num = int(input("Digite um número de 4 dígitos: "))

# Validação de tipo e faixa
if num < 0 or num > 9999:
    print("Número inválido.")
else:

    # Separar dígitos
    d1 = num // 1000
    d2 = (num % 1000) // 100
    d3 = (num % 100) // 10
    d4 = num % 10

    # Verificar repetição (contagem manual)
    iguais = 0

    if d1 == d2 or d1 == d3 or d1 == d4:
        iguais += 1
    if d2 == d3 or d2 == d4:
        iguais += 1
    if d3 == d4:
        iguais += 1

    if iguais >= 3:
        print("Número possui muitos dígitos repetidos.")
    else:

        iteracao = 0

        while num != 6174:

            # Separar dígitos novamente
            d1 = num // 1000
            d2 = (num % 1000) // 100
            d3 = (num % 100) // 10
            d4 = num % 10

            # Ordenação manual (bubble simples)
            if d1 < d2:
                temp = d1
                d1 = d2
                d2 = temp
            if d1 < d3:
                temp = d1
                d1 = d3
                d3 = temp
            if d1 < d4:
                temp = d1
                d1 = d4
                d4 = temp

            if d2 < d3:
                temp = d2
                d2 = d3
                d3 = temp
            if d2 < d4:
                temp = d2
                d2 = d4
                d4 = temp

            if d3 < d4:
                temp = d3
                d3 = d4
                d4 = temp

            # NDD (maior)
            ndd = d1*1000 + d2*100 + d3*10 + d4

            # NDC (menor)
            ndc = d4*1000 + d3*100 + d2*10 + d1

            resultado = ndd - ndc

            iteracao += 1

            print("Iteração", iteracao, ":", ndd, "-", ndc, "=", resultado)

            num = resultado

        print("\nConstante de Kaprekar (6174) atingida em", iteracao, "iterações.")