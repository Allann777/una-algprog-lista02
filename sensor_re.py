import time
import random

# Simulação do sensor de ré de carro
# Este programa simula o comportamento do sensor baseado no pseudocódigo fornecido

def tocar_bipe_continuo():
    print("Bipe contínuo: BEEEEEEP!")

def tocar_bipe_intermitente():
    print("Bipe intermitente: Beep... Beep... Beep...")

def exibir_pare():
    print("Tela: PARE")

def desligar_bipe():
    print("Bipe desligado.")

# Simulação: enquanto a marcha ré estiver engatada (simulado por um loop com condição)
marcha_re_engatada = True  # Simula que a marcha ré está engatada

while marcha_re_engatada:
    # Ler a distância medida pelo sensor (simulado com um valor aleatório entre 0 e 3 metros)
    distancia = random.uniform(0, 3)
    print(f"Distância medida: {distancia:.2f} metros")
    
    if distancia < 0.5:
        tocar_bipe_continuo()
        exibir_pare()
    elif distancia >= 0.5 and distancia < 2.0:
        tocar_bipe_intermitente()
    else:
        desligar_bipe()
    
    # Pausa para simular leitura contínua
    time.sleep(1)
    
    # Para fins de simulação, sair do loop após algumas iterações ou baseado em condição
    # Aqui, simula sair após 10 leituras
    if random.choice([True, False]):  # Simula desengatar a marcha ré aleatoriamente
        marcha_re_engatada = False
        print("Marcha ré desengatada. Saindo do loop.")

print("Fim da simulação.")






