import pygame
import random

pygame.init()


# config a janela do jogo (dimensoes e etc)

LARGURA_TELA = 800
ALTURA_TELA = 600

tela = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA))
pygame.display.set_caption("Acerte o Alvo!")

# definindo cores

PRETO = (0, 0, 0)
Branco = (255, 255, 255)
VERMELHO = (255, 0, 0)

#fluxo principal do jogo
relogio = pygame.time.Clock()
rodando = True


#config do alvo
TAMANHO_ALVO = 50
alvo_rect = pygame.Rect(375, 275, TAMANHO_ALVO, TAMANHO_ALVO)
posicao_alvo = (random.randint(0, LARGURA_TELA - TAMANHO_ALVO), random.randint(0, ALTURA_TELA - TAMANHO_ALVO))

#config a fonte de exib
pontos = 0
fonte = pygame.font.SysFont('Bahnschrift', 35)


while rodando:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            rodando = False
            
            
        if event.type == pygame.MOUSEBUTTONDOWN:
            if alvo_rect.collidepoint(event.pos):
                #mudando a posicao do alvo XD
                alvo_rect.topleft = (random.randint(0, LARGURA_TELA - TAMANHO_ALVO), random.randint(0, ALTURA_TELA - TAMANHO_ALVO))

                pontos += 1
    
    #Criando a logica do game
    
    
    
    #Desenhando na tela
    tela.fill(PRETO)
    
    #novo
    pygame.draw.rect(tela, VERMELHO, alvo_rect)
    
    texto_pontos = fonte.render(f"Pontos: {pontos}", True, Branco)
    tela.blit(texto_pontos, (10, 10))
    
    #atlz
    
    pygame.display.flip()
    relogio.tick(60)
    
    
pygame.quit()