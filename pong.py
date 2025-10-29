import pygame
import random

pygame.init()

LARGURA_TELA = 800
ALTURA_TELA = 600

tela = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA))
pygame.display.set_caption("Pong")

#cores

PRETO = (0, 0, 0)
BRANCO = (255, 255, 255)

#constantes do jogo
LARGURA_RAQUETE = 15
ALTURA_RAQUETE = 100
VELOCIDADE_RAQUETE = 7

RAIO_BOLA = 10
VELOCIDADE_BOLA_X = 5
VELOCIDADE_BOLA_Y = 5

# fonte e placar
fonte_placar = pygame.font.Font(None, 50)
placar_esquerdo = 0
placar_direito = 0

#classes do jogo
class Raquete:
    
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, LARGURA_RAQUETE, ALTURA_RAQUETE)

        #desenhar a raquete
    def desenhar(self, tela):
        pygame.draw.rect(tela, BRANCO, self.rect)
        
        #VERIF SE A TECLA FOI PRESSIONADA
        
    def mover(self, tecla_cima, tecla_baixo):
        teclas = pygame.key.get_pressed()
        if teclas[tecla_cima] and self.rect.top > 0:
            self.rect.y -= VELOCIDADE_RAQUETE
        if teclas[tecla_baixo] and self.rect.bottom < ALTURA_TELA:
            self.rect.y += VELOCIDADE_RAQUETE
        
        
        
class bola:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x - RAIO_BOLA, y - RAIO_BOLA, RAIO_BOLA * 2, RAIO_BOLA * 2)      
        
        #VEL/DIR
        self.vel_x = VELOCIDADE_BOLA_X * random.choice((1, -1))
        self.vel_y = VELOCIDADE_BOLA_Y * random.choice((1, -1))
        
        #DESENHAR A BOLA
    def desenhar(self, tela):
        pygame.draw.ellipse(tela, BRANCO, self.rect)
        
    def mover(self):
        self.rect.x += self.vel_x
        self.rect.y += self.vel_y
        
    def verificar_colisoes(self, raquete_esquerda, raquete_direita):
        #colisao com as paredes superior e inferior
        if self.rect.top <= 0 or self.rect.bottom >= ALTURA_TELA:
            self.vel_y *= -1
            
        #colisao com as raquetes
        if self.rect.colliderect(raquete_esquerda): 
            self.vel_x *= -1
        
            
        if self.rect.colliderect(raquete_direita):
            self.vel_x *= -1

    #reset
    def resetar(self):
        # centralizar com inteiros
        self.rect.x = int(LARGURA_TELA / 2 - RAIO_BOLA)
        self.rect.y = int(ALTURA_TELA / 2 - RAIO_BOLA)
        
        self.vel_x *= -1
        self.vel_y = VELOCIDADE_BOLA_Y * random.choice((1, -1))
        
        
        pygame.time.delay(500)  #0.5s de delay antes de reiniciar a bola
        
        
    

#criando as raquetes
raquete_esquerda = Raquete(10, (ALTURA_TELA - ALTURA_RAQUETE) // 2)
raquete_direita = Raquete(LARGURA_TELA - 10 - LARGURA_RAQUETE, (ALTURA_TELA - ALTURA_RAQUETE) // 2)

minha_bola = bola(LARGURA_TELA / 2, ALTURA_TELA / 2)
   

relogio = pygame.time.Clock()
rodando = True 

while rodando:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            rodando = False

    # atualiza entrada e física primeiro
    raquete_esquerda.mover(pygame.K_w, pygame.K_s)
    raquete_direita.mover(pygame.K_UP, pygame.K_DOWN)
    minha_bola.mover()
    minha_bola.verificar_colisoes(raquete_esquerda.rect, raquete_direita.rect)

    # contar pontos quando a bola passar das extremidades
    if minha_bola.rect.left <= 0:
        placar_direito += 1
        minha_bola.resetar()
    elif minha_bola.rect.right >= LARGURA_TELA:
        placar_esquerdo += 1
        minha_bola.resetar()
        
        
    #definir vencedor
    vencedor = None
    if placar_esquerdo >= 5:
        vencedor = "Jogador Esquerdo"
    elif placar_direito >= 5:
        vencedor = "Jogador Direito"
    if vencedor:
        texto_vencedor = fonte_placar.render(f"{vencedor} venceu!", True, BRANCO)
        tela.fill(PRETO)
        tela.blit(texto_vencedor, ((LARGURA_TELA - texto_vencedor.get_width()) // 2,
                                   (ALTURA_TELA - texto_vencedor.get_height()) // 2))
        pygame.display.flip()
        pygame.time.delay(6000)  # mostra a mensagem por 3 segundos
        rodando = False

    # desenha tudo de uma vez
    tela.fill(PRETO)
    raquete_esquerda.desenhar(tela)
    raquete_direita.desenhar(tela)
    minha_bola.desenhar(tela)

    texto_esquerdo = fonte_placar.render(str(placar_esquerdo), True, BRANCO)
    texto_direito = fonte_placar.render(str(placar_direito), True, BRANCO)
    # posiciona na parte superior (metade esquerda e direita)
    tela.blit(texto_esquerdo, (LARGURA_TELA//4 - texto_esquerdo.get_width()//2, 10))
    tela.blit(texto_direito, (3*LARGURA_TELA//4 - texto_direito.get_width()//2, 10))

    pygame.display.flip()
    relogio.tick(60)
    
pygame.quit()