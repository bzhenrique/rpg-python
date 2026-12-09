import random
from time import sleep

#colocar as regras e como funciona o jogo, como o jogador pode evoluir, como ele pode ganhar dinheiro, como ele pode comprar itens, etc.

nome = str(input('Digite o nome do seu personagem: ')).capitalize()
life = 100
melee = 40
gold = 0
level = 1
store = {'Poção de vida': 10, 'Poção de força': 15, 'Sair da loja': 0}

lista = ('Wyvern da Montanha', 'Grifo do Príncipe', 'Gnomo da Floresta')#, 'Lobo-Terrível'
inimigo = random.choice(lista)

print()

inimigos = {
    'Wyvern da Montanha': 180, 
    'Grifo do Príncipe': 160, 
    'Gnomo da Floresta': 120
}
#colocar opções pra onde ele pode ir, exemplo: Floresta, Montanha, Castelo, etc. Onde cada lugar tem inimigos específicos de cada lugar, e dependendo do nível do jogador, ele pode enfrentar os bosses, dependendo tb ele pode ir pra outros lugares
sleep(1)

print(f'Main: {nome} | Nível: {level}')
print(f'HP: {life}/100| MELEE: {melee}/40')
print('- - - - - - - - - - - - - - - - - -')

text = ('''Seja bem-vindo(a) à Vila dos Ferreiros!''')

for letra in text:
    print(letra, end='', flush=True)
    sleep(0.05)
print()
sleep(1)

print('''Sua jornada começa!

1 - Ir para Floresta Sombria
2 - Ir para Castelo Brilhante 
3 - Ir para Montanha Suspeita
4 - Ficar na Vila dos Ferreiros''')

sleep(1)
change_one = int(input('Qual será sua escolha? '))
print()

if change_one == 1:
    inimigo = 'Gnomo da Floresta'
elif change_one == 2:
    inimigo = 'Grifo do Príncipe'
elif change_one == 3:
    inimigo = 'Wyvern da Montanha'
sleep(1)

enemy_life = 0
if inimigo == 'Wyvern da Montanha':
    enemy_life = 180
elif inimigo == 'Grifo do Príncipe':
    enemy_life = 160
elif inimigo == 'Gnomo da Floresta':
    enemy_life = 120
sleep(1)

attack = 0
if inimigo == 'Wyvern da Montanha':
    attack = 40
elif inimigo == 'Grifo do Príncipe':
    attack = 30
elif inimigo == 'Gnomo da Floresta':
    attack = 25
sleep(1)

text = (f'Um {inimigo} apareceu...!')

for letra in text:
    print(letra, end='', flush=True)
    sleep(0.05)
print()
sleep(1)

print()
print(f'Oponente: {inimigo}')
print(f'HP: {enemy_life:.0f} | ATTACK: {attack}')
print('- - - - - - - - - - - - - - - - - -')
sleep(1)

print('''1 - ATAQUE FÍSICO COM A ESPADA
2 - USAR ITEM
3 - LOJA''')

sleep(1)
change_two = int(input('O que deseja fazer? '))
print()

if change_two == 1:
    print(f'Você acertou um golpe no {inimigo} causando {melee} de dano!')
    print()
    sleep(1)
    enemy_life -= melee
    print(f'Oponente: {inimigo}')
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
        print(f'O {inimigo} contra-atacou e causou {attack} de dano!')
        sleep(1)
        print()
        print(f'Main: {nome} | Nível: {level}')
        print(f'HP: {life}/100 | MELEE: {melee}/40')
        print('- - - - - - - - - - - - - - - - - -')
        print('Pressione ENTER para continuar...')
        input()
        sleep(1)
    if enemy_life > 0:
        print(f'Você acertou um golpe no {inimigo} causando {melee} de dano!')
        sleep(1)
        print()
        print(f'Oponente: {inimigo}')
        print(f'HP: {enemy_life:.0f} | ATTACK: {attack}')
        print('- - - - - - - - - - - - - - - - - -')
        print('Pressione ENTER para continuar...')
        input()
        sleep(1)

if enemy_life <= 0:
    print(f'Você derrotou o {inimigo}!')
    sleep(1)
    print('-=' * 22)
    print(f'A vitória é sua! Parabéns pela conquista {nome}!')
    print()
    exit()

#a cada vitória, ganha exp e ouro