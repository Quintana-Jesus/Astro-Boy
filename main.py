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
    if contador_frames >= config.FRECUENCIA_APARICION:
        enemigos.append(Enemigo())
        contador_frames = 0
    for enemigo in enemigos[:]:
        enemigo.mover()
        if jugador.rect.colliderect(enemigo.rect):
            print(f"\t GAME OVER! \t\n",
                f"Puntuacion: {puntuacion}\t")
            jugando = False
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

pygame.quit()
sys.exit()