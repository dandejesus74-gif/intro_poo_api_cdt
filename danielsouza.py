''' 
'''













import requests

url_api = "https://economia.awesomeapi.com.br/last/USD-BRL,EUR-BRL"


resposta = requests.get(url_api)

if resposta.status_code == 200:
    dados = resposta.json()
    print('conexao estabelecida com sucesso')
else:
    print(f'erro na requisiçao {resposta.status_code}')



    cotacao_dolar = dados['USDBRL']['bid']
    nome_moeda = dados['USDBRL']['name']

print(f'moeda: {nome_moeda}')
print(f'valor atual de compra: R$ {float(cotacao_dolar):.2f}')
