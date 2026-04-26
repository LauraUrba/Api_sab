## Descrição

Este projeto consome a API pública **TheAudioDB** para buscar informações sobre artistas e bandas musicais. O usuário digita o nome de um artista e o programa retorna:

- Nome do artista
- Estilo musical
- País de origem
- Ano de formação
- Gravadora
- Biografia (em português ou inglês)

---

## Código Final

```python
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
```

---

## Erros Encontrados e Soluções

### Erro 1: Artista não era encontrado

**Problema:** Ao digitar `Anitta`, o programa retornava `X artista 'Anitta' não encontrado.`

```
Escreva o nome do artista ou banda: Anitta
X artista 'Anitta' não encontrado.
```

**Causa:** A variável que guardava o nome digitado estava sendo sobrescrita. O código original usava `artista` para duas coisas diferentes:
1. Guardar o nome digitado (`artista = input(...)`)
2. Guardar o JSON retornado (`artista = dados.get('artists')`)

**Solução:** Mudei o nome da variável do input para `antena`. Isso evitou a confusão entre o nome digitado e os dados da API.

```python
# Antes (errado)
artista = input('Escreva o nome do artista: ')
artista = dados.get('artists')  # sobrescreveu o nome!

# Depois (correto)
antena = input('Escreva o nome do artista: ')
artistas = dados.get('artists')  # variáveis diferentes!
```

---

### Erro 2: URL não substituía a variável

**Problema:** A URL estava com aspas normais, então `{antena}` virava literal `"{antena}"` e não o nome digitado.

```python
# Antes (errado)
url = "https://...search.php?s={antena}"   # enviava s={antena}

# Depois (correto)
url = f"https://...search.php?s={antena}"  # enviava s=Anitta
```

**Observação:** A adição do `f` antes das aspas é chamada de **f-string** e permite inserir variáveis dentro da string.

---

### Erro 3: Nome do campo JSON incorreto

**Problema:** O código usava `a.get('Artists', '0')` mas o campo correto na API é `strArtist`.

**Solução:** Mudei para os nomes reais dos campos retornados pela API:

| O que eu queria | Campo correto |
| :--- | :--- |
| Nome do artista | `strArtist` |
| Estilo | `strStyle` |
| País | `strCountry` |
| Ano de formação | `intFormedYear` |
| Gravadora | `strLabel` |
| Biografia PT | `strBiographyPT` |
| Biografia EN | `strBiographyEN` |

---

## ✅ Testes Realizados

### Teste 1: Anitta

```
Escreva o nome do artista ou banda: Anitta

============================================================
Nome: Anitta
Estilo: Latin
País: Rio de Janeiro, Brazil
Formação: 2010
Gavadora: Warner Bros. Records

Biografia (resumo):
Larissa de Macedo Machado, conhecida por seu nome artístico Anitta, é uma cantora, compositora e dançarina brasileira...
============================================================
```

### Teste 2: Scorpions

```
Escreva o nome do artista ou banda: Scorpions

============================================================
Nome: Scorpions
Estilo: Rock/Pop
País: Hannover, Germany
Formação: 1965
Gavadora: Sony BMG Music Entertainment

Biografia (resumo):
Scorpions é uma banda de rock originária de Hanôver, Alemanha fundada em 1965...
============================================================
```

---

## Como Executar

1. Certifique-se de ter o Python instalado:
   ```bash
   python --version
   ```
   
2. Execute o ambiente virtual `.venv`:
   ```bash
   source .venv/bin/activate
   ```

3. Instale a biblioteca `requests`:
   ```bash
   pip install requests
   ```

4. Execute o programa:
   ```bash
   python main.py
   ```

---

## API Utilizada

- **Nome:** TheAudioDB Free Music API
- **Versão:** v1 (gratuita, ideal para iniciantes)
- **Base URL:** `https://www.theaudiodb.com/api/v1/json/123/`
- **Autenticação:** Chave pública `123` na URL
- **Limite:** 30 requisições por minuto

---

## Autora

Laura - Projeto para disciplina de API. 