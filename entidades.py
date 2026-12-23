import config, pygame, random

class Jugador:
    def __init__(self):
        x = config.ANCHO // 2 - config.JUGADOR_TAMANO // 2
        y = config.ALTO // 2 - config.JUGADOR_TAMANO // 2

        self.rect = pygame.Rect(x, y, config.JUGADOR_TAMANO, config.JUGADOR_TAMANO)
        self.velocidad = config.JUGADOR_VELOCIDAD

    def mover(self):
        teclas = pygame.key.get_pressed()

        if teclas[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.x -= self.velocidad
        if teclas[pygame.K_RIGHT] and self.rect.right < config.ANCHO:
            self.rect.x += self.velocidad
        if teclas[pygame.K_UP] and self.rect.top > 0:
            self.rect.y -= self.velocidad
        if teclas[pygame.K_DOWN] and self.rect.bottom < config.ALTO:
            self.rect.y += self.velocidad

    def dibujar(self, pantalla):
        pygame.draw.rect(pantalla, config.COLOR_JUGADOR, self.rect)


class Enemigo:
    def __init__(self):
        tam = config.ENEMIGO_TAMANO
        vel = config.ENEMIGO_VELOCIDAD
        lado = random.choice(["arriba", "abajo", "izquierda", "derecha"])

        if lado == "arriba":
            x = random.randint(0, config.ANCHO - tam)
            y = -tam
            self.vel_x = 0
            self.vel_y = vel

        elif lado == "abajo":
            x = random.randint(0, config.ANCHO - tam)
            y = config.ALTO
            self.vel_x = 0
            self.vel_y = -vel

        elif lado == "izquierda":
            x = -tam
            y = random.randint(0, config.ALTO - tam)
            self.vel_x = vel
            self.vel_y = 0

        elif lado == "derecha":
            x = config.ANCHO
            y = random.randint(0, config.ALTO - tam)
            self.vel_x = -vel
            self.vel_y = 0

        self.rect = pygame.Rect(x, y, tam, tam)

    def mover(self):
        self.rect.x += self.vel_x
        self.rect.y += self.vel_y

    def dibujar(self, pantalla):
        pygame.draw.rect(pantalla, config.COLOR_ENEMIGO, self.rect)

    def fuera_de_pantalla(self):
        return (
            self.rect.top > config.ALTO or
            self.rect.bottom < 0 or
            self.rect.left > config.ANCHO or
            self.rect.right < 0
        )

