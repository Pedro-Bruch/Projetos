import random, os, time

#bora = "##########\n##########\n##########"
#print(bora)
#pular = input(" ")
#bora2 = "#########\n##########\n##########"
#print(bora2)

terra = "##########\n##########\n##########\n##########"
ferramenta = ["básica","média","avançada"]
ferramenta_vida = ["básica","média","avançada"]
money = 0
def clear():
    os.system("cls" if os.name == "nt" else "clear")
    
while True:
    print("="*50)
    print("MENU")
    print("="*50)
    print(f"Dinheiro: R$ {money}")
    print(f"Ferramenta: {ferramenta[0]}")
    esc = int(input("[1]- Cavar\n[2]- Inventário\n[3]- Itens\n[4]- Vender\n[5]- Loja de Itens"))
    match(esc):
        case 1:
            print("Vida Ferramenta {ferramenta_vida[0]}")
    
    
    