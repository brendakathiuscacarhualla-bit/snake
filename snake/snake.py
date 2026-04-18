import pygame
import sys
import random

# CONFIGURACIÓN
ANCHO = 500
ALTO = 500
TAM_CUADRO = 20
FPS = 9   # ¡AJUSTA AQUÍ! (menor= más lento; prueba 8-11)

# COLORES
NEGRO  = (22, 17, 29)
VERDE  = (60, 220, 132)
VERDE_BORDE = (24, 110, 62)
ROJO   = (230, 40, 40)
ROJO_BORDE = (150, 20, 46)
GRIS   = (44, 40, 53)
CUADRICULA = (49, 41, 64)
BLANCO = (242, 243, 250)
FND    = (29, 21, 45)

pygame.init()
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Snake Arcade Pro")
fuente = pygame.font.SysFont('consolas', 25)
clock = pygame.time.Clock()

def dibujar_cuadricula():
    for x in range(0, ANCHO, TAM_CUADRO):
        pygame.draw.line(pantalla, CUADRICULA, (x,0), (x,ALTO))
    for y in range(0, ALTO, TAM_CUADRO):
        pygame.draw.line(pantalla, CUADRICULA, (0,y), (ANCHO,y))

def dibujar_snake(snake):
    for i, pos in enumerate(snake):
        color = VERDE if i == 0 else VERDE
        borde = VERDE_BORDE
        rect = pygame.Rect(pos[0], pos[1], TAM_CUADRO, TAM_CUADRO)
        pygame.draw.rect(pantalla, color, rect)
        pygame.draw.rect(pantalla, borde, rect, 3)

def dibujar_comida(comida):
    rect = pygame.Rect(comida[0], comida[1], TAM_CUADRO, TAM_CUADRO)
    pygame.draw.rect(pantalla, ROJO, rect)
    pygame.draw.rect(pantalla, ROJO_BORDE, rect, 3)

def mostrar_mensaje(texto, color=BLANCO):
    msj = fuente.render(texto, True, color)
    rect = msj.get_rect(center=(ANCHO//2, ALTO//2))
    pantalla.blit(msj, rect)

def mostrar_puntaje(puntaje):
    msj = fuente.render(f"Puntaje: {puntaje}", True, VERDE)
    pantalla.blit(msj, (10,10))

def game_over(puntaje):
    pantalla.fill(FND)
    mostrar_mensaje(f"¡Game Over! Puntaje: {puntaje}", ROJO)
    pygame.display.flip()
    # Espera a que el usuario toque una tecla
    esperando = True
    while esperando:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.KEYDOWN:
                esperando = False

def loop_juego():
    snake = [[100,100],[80,100],[60,100]]
    direccion = "DERECHA"
    comida = [random.randrange(0, ANCHO, TAM_CUADRO), random.randrange(0, ALTO, TAM_CUADRO)]
    puntaje = 0

    while True:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and direccion != "ABAJO":
                    direccion = "ARRIBA"
                elif event.key == pygame.K_DOWN and direccion != "ARRIBA":
                    direccion = "ABAJO"
                elif event.key == pygame.K_LEFT and direccion != "DERECHA":
                    direccion = "IZQUIERDA"
                elif event.key == pygame.K_RIGHT and direccion != "IZQUIERDA":
                    direccion = "DERECHA"

        # Mover serpiente
        x, y = snake[0]
        if direccion == "ARRIBA":
            y -= TAM_CUADRO
        elif direccion == "ABAJO":
            y += TAM_CUADRO
        elif direccion == "IZQUIERDA":
            x -= TAM_CUADRO
        elif direccion == "DERECHA":
            x += TAM_CUADRO
        nueva_cabeza = [x, y]
        snake.insert(0, nueva_cabeza)

        # Comer comida
        if snake[0] == comida:
            puntaje += 1
            while True:
                nueva_comida = [random.randrange(0, ANCHO, TAM_CUADRO), random.randrange(0, ALTO, TAM_CUADRO)]
                if nueva_comida not in snake:
                    comida = nueva_comida
                    break
        else:
            snake.pop()

        # Colisiones
        if (x < 0 or x >= ANCHO or y < 0 or y >= ALTO) or (nueva_cabeza in snake[1:]):
            game_over(puntaje)
            return

        # Dibujar todo
        pantalla.fill(FND)
        dibujar_cuadricula()
        dibujar_snake(snake)
        dibujar_comida(comida)
        mostrar_puntaje(puntaje)
        pygame.display.flip()

def main():
    while True:
        loop_juego()

if __name__=="__main__":
    main()