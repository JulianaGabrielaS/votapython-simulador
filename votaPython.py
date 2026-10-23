candidatos = [
    "Promessinha",
    "Influêncio Digital",
    "Impostácio",
    "Dona Burocracia",
]

numeros = [10, 20, 30, 40]
votos = [0, 0, 0, 0]
votos_branco = 0

print('═'*40)
print(f'{'🗳️  VOTA PYTHON':^40}')
print('═'*40)
print('Bem-vindo ao vota Python!')
print('Esta é apenas uma simulação de votação')

while True:
    print('\n' + '═'*40)
    print(f'{'🗳️  CANDIDATOS':^40}\n')

    for i in range(len(candidatos)):
        print(f'[{numeros[i]}]  {candidatos[i]}')

    print('\n[50]   Votar em branco\n')
    print('═'*40)
    print('[0]    Encerrar votação')

    print('═'*40)
    numero = input('Digite o número do candidato: ')

    if numero == '0':
        break

    if not numero.isdigit():
        print('\n' + '═'*40)
        print(f'{'⚠️  ATENÇÃO':^40}\n')
        print('Entrada inválida!\nDigite apenas o número da opção desejada.')
    
        continue

    numero = int(numero)

    if numero == 50:
        print('\n' + '═'*40)
        print(f'{'VOTO EM BRANCO':^40}')
        print(f'{'Você escolheu votar em branco':^40}')

    elif numero in numeros:
        indice = numeros.index(numero)

        print('\n' + '═'*40)
        print(f'{'CONFIRMAÇÃO DE VOTO':^40}')
        print('═'*40)

        print('CANDIDATO ESCOLHIDO')
        print(f'\nNúmero: {numeros[indice]}')
        print(f'Candidato: {candidatos[indice]}')
        print('═'*40)
    else:
        print('═'*40)
        print(f'{'⚠️  ATENÇÃO':^40}\n')
        print('Número inválido!\n')
        print('Escolha um dos números disponíveis: \n10, 20, 30, 40 ou 50')
        continue

    confirma = input('\n[S] CONFIRMA VOTO \n[N] CORRIGIR ESCOLHA.\n\n-> Confirma seu voto?  ').strip().lower()
    print('═'*40)

    while confirma not in ('s', 'n'):
        print(f'{'⚠️  ATENÇÃO':^40}\n')
        print('Resposta inválida! Digite S ou N.')
        print('Digite S para confirmar ou N para corrigir.\n')

        confirma = input('-> Confirma seu voto? ').strip().lower()
        print('═'*40)

    if confirma == 'n':
        print('↩️  Voto não registrado.')
        print('Você poderá escolher novamente.')
        continue

    if numero == 50:
        votos_branco += 1
        print('✅ Voto em branco registrado!')
    else:
        votos[indice] += 1
        print('✅ Voto registrado!')

    continua = input('Deseja votar novamente? [S/N]: ').strip().lower()

    while continua not in ('s', 'n'):
        print('⚠️  Resposta inválida! Digite S ou N.')
        continua = input('Deseja votar novamente? [S/N]: ').strip().lower()

    if continua == 'n':
        break


print('\n' + '═'*40) #pula uma linha e adiciona "═"
print(f'{'📊 APURAÇÃO FINAL':^40}')
print('═'*40)

total_candidatos = sum(votos)
total = total_candidatos + votos_branco

if total == 0:
    print(f'{'NENHUM VOTO REGISTRADO':^40}')
    print(f'\nA votação foi encerrada sem votos')
    print('Não há resultado para apresentar.')
    print('═'*40)
else: 
    print('RESUMO DA VOTAÇÃO\n')
    print(f'Total de votos registrados: {total}')
    print(f'Votos nos candidatos: {total_candidatos}')
    print(f'Votos em branco: {votos_branco}')

    print('\n' + '═'*40)
    print(f'{'RESULTADO POR CANDIDATO':^40}')
    print('═'*40)

    for i in range(len(candidatos)):
        porcentagem = (votos[i] / total) * 100
        print(f'{candidatos[i]}: {votos[i]} votos ({porcentagem:.1f}%)')

    porcentagem_brancos = (votos_branco / total) * 100
    print(f'Votos em branco: {votos_branco} ({porcentagem_brancos:.1f}%)')

    #Identifica a maior quantidade de votos
    if total_candidatos > 0:
        maior_votos = max(votos)
        vencedores = []

        for i in range(len(candidatos)):
            if votos[i] == maior_votos:
                vencedores.append(candidatos[i])

        print('\n' + '═'*40)
        print(f'{'🏆 RESULTADO FINAL':^40}')
        print('═'*40)

        if len(vencedores) == 1:
            print(f'\nVencedor: {vencedores[0]}!')
            print(f'Votos recebidos: {maior_votos}')
            print('═'*40)
        else:
            print(f'{'EMPATE NA APURAÇÃO!':^40}')
            print(f'\nOs candidatos terminaram empatados.')
            print('\nCandidatos: ')

            for candidato in vencedores:
                print(f' - {candidato}')

            print(f'\nVotos recebidos por cada um: {maior_votos}')
            print('═'*40)
    else:
        print('\n' + '═'*40)
        print(f'{'NENHUM CANDIDATO VENCEU':^40}')
        print('\nNenhum candidato recebeu votos.')
        print('Não é possível declarar um vencedor')
        print('═'*40)
