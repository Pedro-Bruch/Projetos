import os
import time
import random

vida = 100
dano = 1
xp = 0
level = 1
xp_neces = 250
tutorial_treinamento = True
saldo = 0
#def menu():

vida_treinamento = {
    "formiga": 50,
    "slime": 650
}

def menu_jogo():
    global xp, level, dano
    print("="*50)
    print("                    JOGO")
    print("="*50)
    print(f"\nLEVEL = {level}")
    print(f"XP = {int(xp)}/{int(xp_neces)}")
    print(f"FORÇA = {dano:.1f}")
    print(f"DINHEIRO = R$ {saldo}\n")
    print(f"[1] - Área de treinamento")
    print(f"[2] - Bosses")
    print(f"[3] - Armas e Armaduras")

def clear():
    os.system("cls" if os.name == "nt" else "clear")
    
def ganhar_xp():
    global xp, level, xp_neces    
    xp += 10    
    if xp >= xp_neces:
        xp -= xp_neces
        level += 1
        xp_neces += xp_neces * 1.5
        clear()
        print("você subiu um nível.")
        time.sleep(1)
        
def luta():
    global vida, vida_treinamento
    vida_fixa = vida
    vida_fixa = vida
                vida_formiga = vida_treinamento["formiga"]
                clear()
                print("começando a luta...")
                time.sleep(1)
                print(f"Formiga {vida_formiga}/{vida_treinamento["formiga"]} hp")
                print(f"Você {vida}/{vida_fixa}")
                print("Você começa atacando, tenha uma boa luta.")
        
def menu_treinamento():
    global xp, tutorial_treinamento
    clear()
    
    if tutorial_treinamento == True:
        print("Olá, vamos para o seu primeiro treinamento.")
        time.sleep(2)
        print("Aqui temos varios mobs para matar e conseguir dinheiro.")
        time.sleep(2)
        print("Vamos começar olhando o primeiro mob.")
        time.sleep(1)
        print("="*50)
        print("              ÁREA DE TREINAMENTO")
        print("="*50)
        print(f"FORÇA = {dano:.1f}")
        print(f"DINHEIRO = R$ {saldo}\n")
        print(f"[1] - Formiga lvl 1")
        time.sleep(1)
        esc = int(input("Clique 1 para lutar contra a formiga: "))
        if esc == 1:
            vida_fixa = vida
            vida_formiga = vida_treinamento["formiga"]
            clear()
            print("começando a luta...")
            time.sleep(1)
            print(f"Formiga {vida_formiga}/{vida_treinamento["formiga"]} hp")
            print(f"Você {vida}/{vida_fixa}")
            print("Você começa atacando, tenha uma boa luta.")
            
        
        
    else:
        print("="*50)
        print("              ÁREA DE TREINAMENTO")
        print("="*50)
        print(f"FORÇA = {dano:.1f}")
        print(f"DINHEIRO = R$ {saldo}\n")
        print(f"[1] - Formiga lvl 1")
        print(f"[2] - Slime lvl 10")
        print(f"[3] - Lobo lvl 45")
        print(f"[4] - Armas e Armaduras")

while True:
    clear()
    menu_jogo()
    clique = input("...Clique enter para ganhar xp...\n") 
    
    if clique == "":
        ganhar_xp()
    elif clique == '1':
        menu_treinamento()
    
    