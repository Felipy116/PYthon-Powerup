# bibliotecas = pacotes de códigos

#pip install pyautogui

#Passo a passo do programa



import pyautogui
import time
pyautogui.PAUSE = 1.5
link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"
#pyautogui.click -> clica
#pyautogui.write -> escreve um texto 
#pyautogui.press -> aperta uma tecla 
#pyautogui.hotkey -> aperta um atalho (hotkey)

# Passo 1 : Entrar no sistema da empresa 
#abrir o navegador
pyautogui.press('win')
pyautogui.write('chrome') 
pyautogui.press('enter')
pyautogui.click(x=1423, y=482)
pyautogui.scroll(-50000)
pyautogui.click(x=1093, y=486)
# Passo 2 : Fazer login 
pyautogui.click(x=2821, y=75)
pyautogui.write(link)
pyautogui.press('enter')
# fazer uma pausa para a página carregar
time.sleep(3)
pyautogui.click(x=3356, y=508)
pyautogui.write("felipyaguiar10033@gmail.com")
pyautogui.press('tab')
pyautogui.write("123456789")
pyautogui.press('tab')
pyautogui.press('enter')
# fazer uma pausa para a página carregar
time.sleep(4)
# Passo 3 : Abrir a base de dados (importar o arquivo)
#pip install pandas openpyxl
import pandas 

tabela = pandas.read_csv("produtos.csv")
print(tabela)


for linha in tabela.index:
    # Passo 4 : Cadastrar 1 produto

    #codigo
    pyautogui.click(x=3271, y=366) #clicar no primeiro campo do codigo

    codigo = str(tabela.loc[linha, "codigo"]) #pegar o código do produto da linha atual
    pyautogui.write(codigo) #escrever o código do produto
    pyautogui.press('tab') #ir para o próximo campo

    #marcar 
    marca = str(tabela.loc[linha, "marca"]) #pegar a marca do produto da linha atual
    pyautogui.write(marca) #escrever a marca do produto1Mouse   1       
    pyautogui.press('tab') #ir para o próximo campo

    #tipo 
    tipo = str(tabela.loc[linha, "tipo"]) #pegar o tipo do produto da linha atual
    pyautogui.write(tipo) #escrever o tipo do produto
    pyautogui.press('tab') #ir para o próximo campo

    #categoria 
    categoria = str(tabela.loc[linha, "categoria"]) #pegar a categoria do produto da linha atual
    pyautogui.write(categoria) #escrever a categoria do produto
    pyautogui.press('tab') #ir para o próximo campo

    #preço 
    preco = str(tabela.loc[linha, "preco_unitario"]) #pegar o preço do produto da linha atual
    pyautogui.write(preco) #escrever o preço unitário do produto
    pyautogui.press('tab') #ir para o próximo campo

    #custo 
    custo = str(tabela.loc[linha, "custo"]) #pegar o custo do produto da linha atual
    pyautogui.write(custo) #escrever o custo do produto
    pyautogui.press('tab') #ir para o próximo campo

    #obs 
    obs = str(tabela.loc[linha, "obs"]) #pegar a observação do produto da linha atual
    if obs != "nan": #verificar se existe uma observação para o produto
       pyautogui.write(obs) #escrever a observação do produto
    pyautogui.press('tab') #ir para o próximo campo #passar para o botão de enviar

    pyautogui.press('enter') #clicar no botão de enviar

    # voltar para o início da página para cadastrar o próximo produto
    pyautogui.scroll(50000)


# Passo 5 : Repetir o passo 4 até acabar a lista de produtos