catalogo = [
    {
        'autor': 'Machado de Assis',
        'titulo': 'Pedras Tumbas',
        'paginas': 125,
        'quantidade': 10,
        'aluguel': 13.50,
        'compra': 79.90
    },

    {
        'autor': 'Tiago Moura',
        'titulo': 'Arte De Escapar',
        'paginas': 350,
        'quantidade': 5,
        'aluguel': 25.80,
        'compra': 99.00
    }
]

    
def menu_principal ():
    print('===== LIVRARIA =====')
    print('Digite (1) - Consultar livro')
    print('Digite (2) - Comprar livro')
    print('Digite (3) - Alugar livro')
    print('Digite (4) - Cadastrar livro')
    print('Digite (5) - Alterar livro')
    print('Digite (6) - Excluir livro')
    print('Digite (7) - Sair')

def mostrar_livro (livro):
    print(f"Autor: {livro['autor']}")
    print(f"Título: {livro['titulo']}")
    print(f"Páginas: {livro['paginas']}")
    print(f"Unidade(s): {livro['quantidade']}")
    print(f"Valor de compra: R$ {livro['compra']}")
    print(f"Valor de aluguel: R$ {livro['aluguel']}")

def consultar_livro():
    while True:
        print('===== CONSULTAR LIVRO =====')
        livro_requerido = input('Informe o título do livro ou digite sair: ').title()
        if livro_requerido == 'Sair':
            print('Retornando ao menu anterior...')
            break
        for livro in catalogo:

            if livro_requerido == livro ['titulo']:

                mostrar_livro(livro)

                escolha = int(input(
                    '\nVocê deseja:\n'
                    '(1) Comprar\n'
                    '(2) Alugar\n'
                    '(3) Voltar ao menu\n'
                    'Digite uma opção: '
                ))

                escolha = confirmar_escolha(escolha)

                if escolha == 1:
                    comprar_livro(livro)

                elif escolha == 2:
                    alugar_livro(livro)

                elif escolha == 3:
                    print('Retornando ao menu...')

                break
            
        else:
            print('Livro não encontrado.')

def comprar_livro(livro=None):
    print('===== COMPRAR LIVRO =====')
       
    while True:
        if livro is None:
            livro_requerido = input('Informe o título do livro ou digite sair: ').title()
            if livro_requerido == 'Sair':
                print('Retornando ao menu anterior...')
                return
        
            livro_encontrado = None
            
            for livro_catalogo in catalogo:
                if livro_catalogo ['titulo'] == livro_requerido:
                    livro_encontrado = livro_catalogo
                    break
            
            if livro_encontrado:
                livro = livro_encontrado
                break
            else:
                print('Livro não encontrado!')
        else:
            break
        
                    
        
    print('LIVRO ENCONTRADO.')
    mostrar_livro(livro)
                            
    if livro['quantidade'] <= 0:
        print('Estamos sem estoque deste produto')
        return
        
    while True:
        try:
            opcao_escolhida =int(input('(1) Comprar\n'
                '(2) Voltar ao menu anterior:\n'
                'ESCOLHA UMA DAS OPÇÕES: '))
        except ValueError:
            print('INFORME UMA OPÇÃO VÁLIDA.')
            continue
    
        if opcao_escolhida == 1:
            confirmar = confirmar_operacao()
            if confirmar == False:
                print('Compra cancelada! \nVoltando ao menu anterior...')
                break
            retirar_estoque(livro)
            livro = None
            break
        elif opcao_escolhida == 2:
            print('Compra cancelada! \nVoltando ao menu anterior...')
            livro = None
            break

        else:
            print('Informe uma opção válida.')
            continue

def alugar_livro(livro=None):
    print('===== ALUGAR LIVRO =====')
    
    while True:
        if livro is None:
            livro_requerido = input("Informe o título do livro ou digite 'sair': ").title()
            if livro_requerido == 'Sair':
                print('Voltando ao menu anterior...')
                return
            
            for livro in catalogo:
                if livro['titulo'] == livro_requerido:
                    livro_requerido = livro
                    break
            
            else: 
                print('Livro inexistente em nosso catalogo')
        else:
            break
               
    print('lIVRO ENCONTRADO!')
    mostrar_livro(livro)

    if livro['quantidade'] <= 0:
        print('Estamos sem estoque deste produto')
    while True:
        try:
            opcao_escolhida =int(input('(1) Alugar\n'
                '(2) Voltar ao menu anterior:\n'
                'ESCOLHA UMA DAS OPÇÕES: '))
        except ValueError:
            print('INFORME UM NÚMERO VÁLIDO.')
            continue
        
        if opcao_escolhida == 1:
            confirmar = confirmar_operacao()
            if confirmar:
                retirar_estoque(livro)
            print('ALUGUEL REALIZADO COM SUCESSO!')
            print(f'Estoque restante: {livro["quantidade"]} unidades(s)')
            break
        
        elif opcao_escolhida == 2:
            print('Aluguel cancelado! \nVoltando ao menu anterior...')
            break
        
        else:
            print('OPÇÃO INVÁLIDA!')
            print('Escolha uma opção:')

def cadastrar_livro():
    print('===== CADASTRAR LIVRO =====')     
    autor = input('Digite o nome do autor: ')
    titulo = input('Digite o nome do livro: ')
    paginas = int(input('Digite o número de páginas: '))
    quantidade = int(input('Digite a quantidade disponível: '))
    compra = float(input('Digite o valor de compra: '))
    aluguel = float(input('Digite o valor de aluguel: '))

    novo_livro = {
        'autor': autor,
        'titulo': titulo,
        'paginas': paginas,
        'quantidade': quantidade,
        'compra': compra,
        'aluguel': aluguel
    }

    catalogo.append(novo_livro)

    print('\nLivro cadastrado com sucesso!')
    print(f"O último livro cadastrado foi '{catalogo[-1]['titulo']}', do autor {catalogo[-1]['autor']}.")

def alterar_livro():
         
    print('===== ALTERAR LIVRO =====')
            
    while True: 
        
        livro_alterado = input('Informe o título do livro a ser alterado ou digite sair: ').title()
        encontrou = False
        if livro_alterado == 'Sair':
            break
        for livro in catalogo:
            if livro['titulo'] == livro_alterado:
                encontrou = True
                print('LIVRO ENCONTRADO!')
                print(livro)
                print('===== PARTE A SER ALTERADA =====')
                print('(1) alterar nome do autor')
                print('(2) alterar nome do título')
                print('(3) alterar número de páginas')
                print('(4) alterar quantidade disponivel')
                print('(5) alterar valor de compra')
                print('(6) alterar valor de aluguel')
                print('(7) voltar ao menu anterior')
                
                alterar_parte = int(input('Informe a opção que deseja alterar: '))
            
            
                if alterar_parte == 1:
                    alteracao = input('Informe o novo autor: ')
                    livro ['autor'] = alteracao 
                    print('Nome do autor alterado com sucesso!')
                    print(livro)
                    
                
                elif alterar_parte == 2:
                    alteracao = input('Informe o novo título: ')
                    livro ['titulo'] = alteracao
                    print('Título alterado com sucesso!')
                    print(livro)
                    
                
                elif alterar_parte == 3:
                    alteracao = int(input('informe o novo número de páginas: '))
                    livro ['paginas'] = alteracao
                    print('Número de páginas alterado com sucesso!')
                    print(livro)
                    
                
                elif alterar_parte == 4:
                    alteracao = int(input('informe a nova quantidade de volumes disponível: '))
                    livro ['quantidade'] = alteracao
                    print('Quantidade de volumes alterada com sucesso!')
                    print(livro)
                    
                    
                elif alterar_parte == 5:
                    alteracao = float(input('informe o novo valor de compra: '))
                    livro ['compra'] = alteracao
                    print('Novo valor de compra alterado com sucesso!')
                    print(livro)
                    
                
                elif alterar_parte == 6:
                    alteracao = float(input('informe o novo valor de aluguel: '))
                    livro ['aluguel'] = alteracao
                    print('Novo valor de aluguel alterado com sucesso!')
                    print(livro)
                    
                
                elif alterar_parte == 7:
                    print('voltar ao menu anterior')
                    break
                
                
                else: print('OPÇÃO INVÁLIDA!')   
                
        
                    
        if encontrou == False:
            print('Livro não encontrado!')

def excluir_livro():
    print('===== EXCLUIR LIVRO =====')
    
    while True:
                
        livro_requerido = str(input('Informe o título do livro ou digite sair: ')).title()
        encontrou = False
        if livro_requerido == 'Sair':
            print('Retornando ao menu anterior...')
            break
        
        for livro in catalogo:
            if livro ['titulo'] == livro_requerido:
                encontrou = True
                print('livro encontrado!')
                print(livro)
                print('Você deseja excluir este livro? \n'
                    '(1) Para excluir  \n'
                    '(2) Para voltar ao menu anterior')
                opcao_escolhida = int(input('Digite a opção: '))
                if opcao_escolhida <1 or opcao_escolhida >2:
                    print('opção inválida!')
                    break
                
                if opcao_escolhida == 1:
                    catalogo.remove(livro)
                    print(f'LIVRO {livro['titulo']} REMOVIDO COM SUCESSO!')
                    print (f'Total de livros restantes: {len(catalogo)}')
                    break
                
                if opcao_escolhida == 2:
                    print('Retornando ao menu anterior...')
                    break
                    
        if encontrou == False: 
            print('Opção inválida!')

def encerrar_programa():
    print('PROGRAMA ENCERRADO.')

def confirmar_escolha(escolha):
    while escolha < 1 or escolha > 3:

        print('OPÇÃO INVÁLIDA')

        escolha = int(input(
            '(1) Comprar\n'
            '(2) Alugar\n'
            '(3) Voltar ao menu\n'
            'Digite uma opção: '
        ))

    return escolha

def confirmar_operacao():
    while True:
        try:
            op = int(input('Confirma a operação? \n(1) - Sim \n(2) - Não: '))
        except ValueError:
            print('INFORME UM NÚMERO VÁLIDO')
            continue
        
        if op == 1:
            print('Operação validada')
            return True
        elif op == 2:
            print('Operação não validada')
            return False
        
        else:
            print('INFORME UM NÚMERO VÁLIDO')

def retirar_estoque(livro):
    while True:
        try:
            qtde = int(input('Informe a quantidade desejada ou digite 0 para sair:\n'))
        except ValueError:
            print('INFORME UM NÚMERO VÁLIDO')
            continue
        if qtde < 0:
            print('INFORME UM NÚMERO VÁLIDO')
            continue
        elif qtde == 0:
            print('Voltando ao menu anterior...')
            break   
        
        elif qtde <= livro['quantidade']:
            livro['quantidade'] = livro['quantidade'] - qtde
            print(f"Livro: {livro['titulo']}, atualizado com sucesso!")
            return
        
        else:    
            print('NÃO TEMPOS ESTA QUANTIDADE DISPONÍVEL')
            continue
            
    

while True:
    try:
        menu_principal()
        opcao = int(input('Escolha uma opção: '))
    except ValueError:
        print('INFORME UM VALOR VÁLIDO.')
        continue

    if opcao == 1:
        consultar_livro()

    elif opcao == 2:
        comprar_livro()

    elif opcao == 3:
        alugar_livro()
        
    elif opcao == 4:
        cadastrar_livro()

    elif opcao == 5:
        alterar_livro()

    elif opcao == 6:
        excluir_livro()

    elif opcao == 7:
        encerrar_programa()
        break

    else:
        print('OPÇÃO INVÁLIDA')

