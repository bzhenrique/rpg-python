import random
from time import sleep

# colocar as regras e como funciona o jogo, como o jogador pode evoluir, como ele pode ganhar dinheiro, como ele pode comprar itens, etc.

# ======================================
# VARIÁVEIS DO JOGADOR
# ======================================

nome = str(input('Digite o nome do seu personagem: ')).capitalize()
life = 100
melee = 23
gold = 0
level = 1

store = {
    'Poção de vida': 10, 
    'Poção de força': 15, 
    'Sair da loja': 0
}

# ======================================
# DICIONÁRIO DOS INIMIGOS
# ======================================

minions = {
    'Lobo-Terrível': {
        'enemy_life': random.choice([37, 41]),
        'attack': random.choice([16, 17])
    },
    'Harpia': {
        'enemy_life': random.choice([34, 36]),
        'attack': random.choice([14, 15])
    },
    'Treant': {
        'enemy_life': random.choice([29, 32]),
        'attack': random.choice([12, 13])
    }
}

bosses = {
    'Wyvern da Montanha': {
        'enemy_life': 180,
        'attack': 57
    },
    'Grifo do Príncipe': {
        'enemy_life': 150,
        'attack': 49
    },
    'Gnomo da Floresta': {
        'enemy_life': 120,
        'attack': 41
    }
}

# ======================================
# FUNÇÃO START (MENU PRINCIPAL)
# ======================================

def start():

    while True:

        print(
        '''1 - Ir para Floresta Sombria
        2 - Ir para Castelo Brilhante
        3 - Ir para Montanha Suspeita
        4 - Sair do jogo
        ''')
        sleep(1)

        change_local = int(input('O que deseja fazer? '))

        if change_local == 1:
            minion, boss = floresta()

        elif change_local == 2:
            minion, boss = castelo()

        elif change_local == 3:
            minion, boss = montanha()

        elif change_local == 4:
            print('Fechando o programa...')
            break

        else:
            print('Escolha inválida! Fechando o programa...')
            continue

        combate(minion, boss)

# ======================================
# FUNÇÃO DE COMBATE
# ======================================

print(f'Main: {nome} | Nível: {level}')
print(f'HP: {life} | MELEE: {melee}')
print('- - - - - - - - - - - - - - - - - -')

text = ('''========== Seja bem-vindo(a) à Vila dos Ferreiros! ==========''')

for letra in text:
    print(letra, end='', flush=True)
    sleep(0.05)
print()
sleep(1)

print()

sleep(1)

def combate(minion, boss):
    global life
    enemy_life = minions[minion]['enemy_life']
    attack = minions[minion]['attack']

    print()
    text = (f'Um {minion} apareceu...!')

    for letra in text:
        print(letra, end='', flush=True)
        sleep(0.05)

    print()
    sleep(1)
    
    print(f'Oponente: {minion}')
    print(f'HP: {enemy_life:.0f} | ATTACK: {attack}')
    print('- - - - - - - - - - - - - - - - - -')

def floresta():
    minion = 'Treant'
    boss = 'Gnomo da Floresta'
    return minion, boss

def castelo():
    minion = 'Harpia'
    boss = 'Grifo do Príncipe'
    return minion, boss

def montanha():
    minion = 'Lobo-Terrível'
    boss = 'Wyvern da Montanha'
    return minion, boss

sleep(1)

print('''1 - ATAQUE FÍSICO COM A ESPADA
2 - USAR ITEM
3 - LOJA''')

sleep(1)
change_two = int(input('O que deseja fazer? '))
print()

if change_two == 1:
    print(f'Você acertou um golpe no {minion} causando {melee} de dano!')
    print()
    sleep(1)
    enemy_life -= melee
    print(f'Oponente: {minion}')
    print(f'HP: {enemy_life:.0f} | ATTACK: {attack}')
    print('- - - - - - - - - - - - - - - - - -')
    sleep(1)
    print('Pressione ENTER para continuar...')
    input()

elif change_two == 2:
    print('Você não possui itens para usar!')
    sleep(1)
    print('Pressione ENTER para sair...')
    input()
    exit()

elif change_two == 3:
    print('Você não possui ouro para comprar itens!')
    sleep(1)
    print('Pressione ENTER para sair...')
    input()
    exit()

else:
    print('Opção inválida! Retorne ao início do jogo e tente novamente.')
    exit()

sleep(1)

while enemy_life > 0 and life > 0:
    life -= attack
    enemy_life -= melee

    if life > 0:
        print(f'O {minion} contra-atacou e causou {attack} de dano!')
        sleep(1)
        print()
        print(f'Main: {nome} | Nível: {level}')
        print(f'HP: {life} | MELEE: {melee}')
        print('- - - - - - - - - - - - - - - - - -')
        print('Pressione ENTER para continuar...')
        input()
        sleep(1)

    if enemy_life > 0:
        print(f'Você acertou um golpe no {minion} causando {melee} de dano!')
        sleep(1)
        print()
        print(f'Oponente: {minion}')
        print(f'HP: {enemy_life:.0f} | ATTACK: {attack}')
        print('- - - - - - - - - - - - - - - - - -')
        print('Pressione ENTER para continuar...')
        input()
        sleep(1)

if enemy_life <= 0:
    print(f'Você derrotou o {minion}!')
    sleep(1)
    print('-=' * 22)
    print(f'A vitória é sua! Parabéns pela conquista {nome}!')
    print()
    exit()
# a cada vitória, ganha exp e ouro