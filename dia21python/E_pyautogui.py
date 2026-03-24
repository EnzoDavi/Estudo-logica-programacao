#https://dlp.hashtagtreinamentos.com/python/intensivao/login
import pyautogui as pag
import time
import pandas as pd
n = 0

pag.PAUSE = 0.6

#pag.hotkey("ctrl","c") apertar mais de tecla ao mesmo tempo
pag.press("win")
pag.write("chrome")
pag.press("enter")
pag.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login")
pag.press("enter")
time.sleep(5)
pag.press("tab")
pag.write("jabc@hotmail.com")
pag.click(x=835,y=669)
pag.write("pau=30cm")
pag.press("enter")

tabela = pd.read_csv("produtos.csv")

for i in range(len(tabela)):
    pag.click(x=867, y=308)
    pag.write(tabela["codigo"][i])
    pag.press("tab")
    pag.write(tabela["marca"][i])
    pag.press("tab")
    pag.write(tabela["tipo"][i])
    pag.press("tab")
    pag.write(str(tabela["categoria"][i]))
    pag.press("tab")
    pag.write(str(tabela["preco_unitario"][i]))
    pag.press("tab")
    pag.write(str(tabela["custo"][i]))
    if isinstance(tabela["obs"][i],str):
        pag.press("tab")
        pag.write(tabela["obs"][i])
        pag.press("tab")
        pag.press("enter")
        pag.scroll(1000)
    else:
        pag.press("tab")        
        pag.press("tab")
        pag.press("enter")
        pag.scroll(1000)
    