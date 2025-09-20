import os

restaurantes = [{'nome':'Praça', 'categoria': 'Japonesa', 'ativo': True},
                {'nome':'Pizza Suprema', 'categoria': 'Pizza', 'ativo': False},
                {'nome':'Cantina', 'categoria': 'Japonesa', 'ativo': False}
                ]       

def exibir_nome_do_programa():
    #Exibe o nome do programa
    print('''
░██████╗░█████╗░██████╗░░█████╗░██████╗░  ███████╗██╗░░██╗██████╗░██████╗░███████╗░██████╗░██████╗
██╔════╝██╔══██╗██╔══██╗██╔══██╗██╔══██╗  ██╔════╝╚██╗██╔╝██╔══██╗██╔══██╗██╔════╝██╔════╝██╔════╝
╚█████╗░███████║██████╦╝██║░░██║██████╔╝  █████╗░░░╚███╔╝░██████╔╝██████╔╝█████╗░░╚█████╗░╚█████╗░
░╚═══██╗██╔══██║██╔══██╗██║░░██║██╔══██╗  ██╔══╝░░░██╔██╗░██╔═══╝░██╔══██╗██╔══╝░░░╚═══██╗░╚═══██╗
██████╔╝██║░░██║██████╦╝╚█████╔╝██║░░██║  ███████╗██╔╝╚██╗██║░░░░░██║░░██║███████╗██████╔╝██████╔╝
╚═════╝░╚═╝░░╚═╝╚═════╝░░╚════╝░╚═╝░░╚═╝  ╚══════╝╚═╝░░╚═╝╚═╝░░░░░╚═╝░░╚═╝╚══════╝╚═════╝░╚═════╝░''')

def exibir_opcoes():
    #exibe as opções disponiveis do programa
    print('1. Cadastrar restaurante')
    print('2. Listar restaurante')
    print('3. Alternar estado do restaurante')
    print('4. Sair\n') 

def finalizar_app():
    #finaliza o programa puxando a função 'exibir_subtitulo
    exibir_subtitulo('Finalizando app')

def voltar_ao_menu_principal():
    #pede ao usuário uma tecla para voltar ao menu principal
    input('\nAperte uma tecla para voltar ao menu principal: ')
    main()

def opcao_invalida():
    #em caso de erros, exibe a seguinte mensagem:
    print('Opção inválida\n')
    
    voltar_ao_menu_principal()

def exibir_subtitulo(texto):
    #os.system é uma biblioteca importada que limpa os dados anteriores, assim mantendo o terminal limpo
    #abaixo do os.system, é uma decoração para exibir * acima e abaixo dos textos principais.
    os.system('cls')
    linha = '*' * (len(texto) + 4)
    print(linha)
    print(texto)
    print(linha)
    print()


def cadastrar_restaurante():
    #Essa função é responsável por cadastrar um novo restaurante
    #Inputs = Nome do restaurante e Categoria
    #Output = Adiciona um novo restaurante a lista de restaurantes
    exibir_subtitulo('Cadastro de novo restaurante')
    nome_do_restaurante = input('Digite o nome do restaurante que deseja cadastrar: ')
    categoria = input(f'Digite o nome da categoria do restaurante {nome_do_restaurante}: ')
    dados_do_restaurante = {'nome':nome_do_restaurante, 'categoria': categoria, 'ativo': False}
    restaurantes.append(dados_do_restaurante)                                                                              
    print(f'O restaurante {nome_do_restaurante} foi cadastrado com sucesso!')
    
    voltar_ao_menu_principal()

def listar_restaurantes():
    #lista os restaurantes de acordo com a lista no inicio do programa, e caso o usuario cadastre um novo restaurante, ele também será exibido
    exibir_subtitulo('Listando restaurantes: ')
    
    print(f"{'Nome do Restaurante'.ljust(23)}  {'Categoria'.ljust(20)}  Status")
    for restaurante in restaurantes:
        nome_restaurante = restaurante['nome'] 
        categoria = restaurante['categoria']
        ativo = 'ativado' if restaurante['ativo'] else 'desativado'               
        print(f'-  {nome_restaurante.ljust(20)} - {categoria.ljust(20)} - {ativo}')
    
    voltar_ao_menu_principal()

def alternar_estado_restaurante():
    #alterna o estado do restaurante, entre ativo (True) ou desativado (False)
    exibir_subtitulo('Alterando estado do restaurante')
    nome_restaurante = input('Digite o nome do restaurante que deseja alternar o estado: ')
    restaurante_encontrado = False

    for restaurante in restaurantes:
        if nome_restaurante == restaurante['nome']:
            restaurante_encontrado = True
            restaurante['ativo'] = not restaurante['ativo']
            mensagem = f'O restaurante{nome_restaurante} foi ativado com sucesso' if restaurante['ativo'] else f'O restaurante {nome_restaurante} foi desativado com sucesso'
            print(mensagem)
    if not restaurante_encontrado:
        print('O restaurante não foi encontrado')
    


    voltar_ao_menu_principal()

def escolher_opcao():
    #essa função ira destinguir a opção fornecida pelo usuario, para assim exibir uma nova tela
    try:
        opcao_escolhida = int(input("Escolha uma opção: "))
        
        if opcao_escolhida == 1:
            cadastrar_restaurante()
        elif opcao_escolhida == 2:
            listar_restaurantes()
        elif opcao_escolhida == 3:
            alternar_estado_restaurante()
        elif opcao_escolhida == 4:
            finalizar_app()
        else:
            opcao_invalida()
    except:
        opcao_invalida()
    #Try and except serve para testar alguma(s) linha(s) de codigo(s), com o try selecionamos as linhas, e o except escolhemos qual resultado deve ser dado caso ocorra um erro, no caso ele puxa o opcao_invalida().
def main():
    #Main é a função principal, onde normalmente sempre após uma mudança no código, será designado para a função main, a função principal para inicio do programa
    exibir_nome_do_programa()
    exibir_opcoes()
    escolher_opcao()

if __name__ == '__main__':
    main()