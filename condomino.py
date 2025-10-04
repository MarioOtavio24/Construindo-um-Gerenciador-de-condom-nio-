import os
os.system
import matplotlib as mt
from rich.console import Console
from rich.table import Table
from rich.progress import track
import time


while True:
    listadacasa1=[]#======= Lista dos moradores da casa 1 #========
    menu_das_casas=input(''' 
                (1) registrar novo morador
                (2) contas a pagar
                (3) mostrar imagem gráfica            
                ==> ''')
    if menu_das_casas == '1':
        nomedomorador=input("Digite o nome do morador: ")
        idadedomorador= int (input("Dgite a idade do morador: "))
        if idadedomorador < 18:
            print("É proibido registrar menores de idade como morador independente! ")
        else:
            try:
                cpfdomorador=int (input("Digite o Cpf do morador "))
            except:
                print("Aqui nesse campo só poderar ter números!")
                cor_da_casa=input("Qual a cor da casa? ")
                try:
                    quartos= int (input("Quantos Quartos tem? "))
                except:
                    print("Nesse campo só é permitido números!")
                    try:
                        banheiros= int (input("Quantos banheiros tem? "))
                    except:
                        print("Nesse campo só é permitido números!")

