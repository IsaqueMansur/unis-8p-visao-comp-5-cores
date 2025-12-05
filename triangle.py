import sys
import pygame
from OpenGL.GL import *
from pygame.locals import *

def executar():
    pygame.init()
    janela = (800, 600)
    pygame.display.set_mode(janela, DOUBLEBUF | OPENGL)
    pygame.display.set_caption("Atividade 5 - Triângulo RGB")

    glOrtho(0, janela[0], 0, janela[1], -1, 1)

    glClearColor(0.1, 0.1, 0.1, 1.0)

    while True:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

        glBegin(GL_TRIANGLES)
        
        glColor3f(1.0, 0.0, 0.0)       
        glVertex2f(400.0, 400.0)     

        glColor3f(0.0, 1.0, 0.0)
        glVertex2f(300.0, 250.0)

        glColor3f(0.0, 0.0, 1.0)
        glVertex2f(500.0, 250.0)

        glEnd()

        pygame.display.flip()
        pygame.time.wait(10)

if __name__ == "__main__":
    executar()
