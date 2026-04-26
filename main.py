import requests
#import json

antena = input ('Escreva o nome do artista ou banda: ')

url = f"https://www.theaudiodb.com/api/v1/json/123/search.php?s={antena}"

resposta = requests.get(url) # consome a API
#verifica se deu certo a requisição/ no caso a resposta

if resposta.status_code == 200:
    dados = resposta.json()
    #ele vai converter o json para o que o Python entenda
    artistas = dados.get('artists')
    #banda = dados.get('banda')

    if artistas:
        a = artistas[0]
        #b = banda[1] / vai aparecer sobre a banda no terminal então não precisava ser criado tal método, mas deixei ai para não errar novamente.



        print("\n" + "="*60)
        print(f"Nome: {a.get('strArtist', 'N/N')}")
        #print(f" Banda: {b.get('Banda', '0')}")
        print(f"Estilo: {a.get('strStyle', 'N/N')}")
        print(f"País: {a.get('strCountry', 'N/N')}")
        print(f"Formação: {a.get('intFormedYear', 'N/N')}")
        print(f"Gavadora: {a.get('strLabel', 'N/N')}")

        bio = a.get('strBiographyPT'), a.get('strBiographyEN', 'N/N') #bigrafia em portugues ou em inglês, se não existe um pega o outro
        if bio != 'N/N':
            print(f"\n Biografia (resumo):\n{bio[:500]}...")
        print("="*60)
    else:
        print(f"X artista '{antena}' não encontrado.")
        #ao consumir a api ele vai procurar sobre tal artista/banda e vai parecer aqui a resposta se encontrou ou não

else:
    print(f"X Erro na resposta: {resposta.status_code}")