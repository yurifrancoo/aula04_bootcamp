# Crie um dicionário para armazenar informações de um livro,
# incluindo título, autor e ano de publicação. Imprima cada informação

from typing import TypeAlias, Dict, Any, Union

type dicionario = Dict[str, Any]
#dicionario: TypeAlias = Dict[str, Any[str, int]]

# livro: dicionario = {
#     'Titulo': 'Game of Thrones',
#     'Autor': 'Estagiario',
#     'Ano': 2025
# }

dict_livro: dicionario = {}
index_livro = 1

while True:
    index_livro_dicionario: str = f'livro_{index_livro}'

    try:    
        titulo_livro: str = input('Nome do livro: ')
    except TypeError as t:
        print(t)
    except ValueError as v:
        print(v)
    except Exception as e:
        print(e)
    
    try:
        autor_livro: str = input('Autor do livro: ')
    except TypeError as t:
        print(t)
    except ValueError as v:
        print(v)
    except Exception as e:
        print(e)

    try:
        ano_livro: int = int( input( 'Ano do livro: ') )
    except TypeError as t:
        print(t)
    except ValueError as v:
        print(v)
    except Exception as e:
        print(e)
    
    while True:
        try:
            continuacao: str = input('Você quer continuar? (S/N) ')

            if continuacao.strip().lower() in ('s', 'n'):
                break
            else:
                print('Resposta inválida. Insira "S" ou "N".')
        except TypeError as t:
            print(t)
        except ValueError as v:
            print(v)
        except Exception as e:
            print(e)
    
    schema_dicionario: dicionario = {
        'Titulo': titulo_livro,
        'Autor': autor_livro,
        'Ano': ano_livro
    }

    dict_livro[index_livro_dicionario] = schema_dicionario
    
    if continuacao == 'n':
        print('O programa será finalizado...\nEstes foram os livros inseridos: ')
        print(dict_livro)
        break
    else:
        index_livro += 1
        print('Vamos para o próximo livro!\n')