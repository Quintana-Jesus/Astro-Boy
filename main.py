import  config, pygame, sys
from entidades import Jugador, Enemigo

pygame.init()

display = pygame.display.set_mode((config.ANCHO, config.ALTO))
titulo = pygame.display.set_caption("JUEGO")
reloj = pygame.time.Clock()
fuente = pygame.font.SysFont("Arial", 30)

jugador = Jugador()
enemigos = []
puntuacion = 0 
contador_frames = 0
jugando = True
perdio = False


while jugando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            jugando = False

    jugador.mover()

    if puntuacion < 30:
        frecuencia_actual = 30
    elif puntuacion < 60:
        frecuencia_actual = 25
    elif puntuacion < 90:
        frecuencia_actual = 20
    else:
        frecuencia_actual = 15
        
    contador_frames += 1
    if contador_frames >= frecuencia_actual:
        enemigos.append(Enemigo())
        contador_frames = 0
    for enemigo in enemigos[:]:
        enemigo.mover()
        if jugador.rect.colliderect(enemigo.rect):
            jugando = False
            perdio = True
            break
        if enemigo.fuera_de_pantalla():
            enemigos.remove(enemigo)
            puntuacion += 1

    display.fill(config.COLOR_FONDO)
    jugador.dibujar(display)
    for enemigo in enemigos:
        enemigo.dibujar(display)
    texto_puntos = fuente.render(f"Puntos: {puntuacion}", True, config.COLOR_TEXTO)
    display.blit(texto_puntos, (10, 10))
    pygame.display.flip()
    reloj.tick(config.FPS)

if perdio:
    mensaje = f"GAME OVER - Puntos: {puntuacion}"
    texto_fin = fuente.render(mensaje, True, config.COLOR_TEXTO)
    posicion = texto_fin.get_rect(center=(config.ANCHO // 2, config.ALTO // 2))
    display.blit(texto_fin, posicion)
    pygame.display.flip()
    pygame.time.wait(2000)

pygame.quit()
sys.exit()