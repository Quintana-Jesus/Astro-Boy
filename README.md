# Astro-Boy

Juego de esquivar hecho con Python y pygame. Controlas un cuadro azul y evitas los cuadros rojos que entran desde los cuatro bordes de la pantalla. Cuanto más aguantas, más rápido aparecen.

## Cómo se juega

- Muévete con las flechas del teclado.
- Los enemigos entran desde arriba, abajo, izquierda o derecha y cruzan la pantalla en línea recta.
- Cada enemigo que sale de la pantalla sin tocarte suma 1 punto.
- Si un enemigo te toca, pierdes: aparece `GAME OVER` con tu puntuación durante 2 segundos y el juego se cierra.
- La dificultad sube con los puntos. Al empezar aparece un enemigo cada 30 frames (unos 3 por segundo a 90 FPS), y ese intervalo baja a 25, 20 y 15 frames al llegar a 30, 60 y 90 puntos.

## Cómo ejecutarlo

Necesitas Python 3. Se recomienda usar un entorno virtual.

```
pip install pygame
python main.py
```

## Estructura

```
config.py      constantes (tamaños, velocidades, colores)
entidades.py   clases Jugador y Enemigo
main.py        bucle principal del juego
```

## De dónde salió la idea

Este juego lo creé yo a los 16 años y fue mi primer contacto con crear software. Lo hice con el fin de aprender y de juntar las dos cosas que más me gustan: los videojuegos y crear cosas. Hace poco lo retomé para corregir errores y agregar la pantalla de GAME OVER; el resto del juego sigue siendo el original.

## Qué haría distinto hoy

### Lo que ya corregí

1. **Constantes del jugador.** El jugador usaba las constantes del enemigo por un copiar y pegar. Como esas constantes existían, Python no avisó, y el cuadro azul era más pequeño y lento de lo configurado. Hoy reviso cada nombre al copiar código y compruebo el valor con una prueba rápida.
2. **Dificultad que nunca subía.** El juego calculaba `frecuencia_actual`, pero usaba otra constante para decidir cuándo aparecía un enemigo, así que el ritmo no cambiaba. Lo comprobé probando con una puntuación alta a propósito. Hoy pruebo cada regla por separado y no me conformo con ver que el juego corre.
3. **GAME OVER invisible.** El mensaje salía solo en la consola y la ventana se cerraba al instante. Hoy pienso en lo que ve quien juega, no solo en que el código funcione.

### Lo que todavía haría

- Meter el bucle principal en una función `main()` con `if __name__ == "__main__":`, como ya hago en mi proyecto PulseHabits.
- Mover los números de dificultad (30, 60, 90 y las frecuencias 30, 25, 20, 15) a `config.py`.
- Permitir reiniciar la partida sin cerrar el juego.
- Evitar que el jugador se pase unos píxeles del borde de la pantalla.

## Cómo lo revisé

Hice este juego hace tiempo. Lo volví a revisar con Claude como mentor: me señaló los errores de arriba, yo entendí cada uno y los corregí, uno por commit. Se puede ver en el historial del repositorio.