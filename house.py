import OpenGL.GL as gl
import OpenGL.GLUT as glut
import OpenGL.GLU as glu

# Variáveis globais para transformações
angle = 0.0
tx, ty = 0.0, 0.0

def init():
    """Configurações iniciais do OpenGL."""
    gl.glClearColor(0.1, 0.1, 0.2, 1.0)  # Cor de fundo (azul escuro)
    gl.glMatrixMode(gl.GL_PROJECTION)
    gl.glLoadIdentity()
    glu.gluOrtho2D(-2, 2, -2, 2)  # Define o sistema de coordenadas
    gl.glMatrixMode(gl.GL_MODELVIEW)

def draw_house():
    """Desenha uma casa simples usando 3 primitivas geométricas."""
    
    # 1. Base da casa (Quadrado - GL_QUADS)
    gl.glColor3f(0.8, 0.5, 0.2)  # Marrom
    gl.glBegin(gl.GL_QUADS)
    gl.glVertex2f(-0.5, -0.5)
    gl.glVertex2f(0.5, -0.5)
    gl.glVertex2f(0.5, 0.5)
    gl.glVertex2f(-0.5, 0.5)
    gl.glEnd()

    # 2. Telhado (Triângulo - GL_TRIANGLES)
    gl.glColor3f(0.9, 0.1, 0.1)  # Vermelho
    gl.glBegin(gl.GL_TRIANGLES)
    gl.glVertex2f(-0.6, 0.5)
    gl.glVertex2f(0.6, 0.5)
    gl.glVertex2f(0.0, 1.0)
    gl.glEnd()

    # 3. Porta (Retângulo - GL_POLYGON)
    gl.glColor3f(0.4, 0.2, 0.1)  # Marrom escuro
    gl.glBegin(gl.GL_POLYGON)
    gl.glVertex2f(-0.15, -0.5)
    gl.glVertex2f(0.15, -0.5)
    gl.glVertex2f(0.15, 0.0)
    gl.glVertex2f(-0.15, 0.0)
    gl.glEnd()

def display():
    """Função de renderização principal."""
    gl.glClear(gl.GL_COLOR_BUFFER_BIT)
    gl.glLoadIdentity()

    # Aplica transformações
    gl.glTranslatef(tx, ty, 0.0)
    gl.glRotatef(angle, 0.0, 0.0, 1.0)

    draw_house()

    glut.glutSwapBuffers()

def keyboard(key, x, y):
    """Trata eventos de teclado."""
    global angle, tx, ty
    
    # Converte bytes para string se necessário
    if isinstance(key, bytes):
        key = key.decode("utf-8")

    if key == 'r':  # Rotaciona
        angle += 10.0
    elif key == 'a':  # Move para esquerda
        tx -= 0.1
    elif key == 'd':  # Move para direita
        tx += 0.1
    elif key == 'w':  # Move para cima
        ty += 0.1
    elif key == 's':  # Move para baixo
        ty -= 0.1
    elif key == '\x1b':  # Tecla ESC para sair
        import sys
        sys.exit()

    glut.glutPostRedisplay()

def main():
    """Função principal para configurar o GLUT e iniciar o loop."""
    glut.glutInit()
    glut.glutInitDisplayMode(glut.GLUT_DOUBLE | glut.GLUT_RGB)
    glut.glutInitWindowSize(600, 600)
    glut.glutInitWindowPosition(100, 100)
    glut.glutCreateWindow(b"Atividade 06 - Introducao ao OpenGL")
    
    init()
    
    glut.glutDisplayFunc(display)
    glut.glutKeyboardFunc(keyboard)
    
    print("Comandos:")
    print(" 'r' - Rotacionar a casa")
    print(" 'w, a, s, d' - Mover a casa")
    print(" 'ESC' - Sair")
    
    glut.glutMainLoop()

if __name__ == "__main__":
    main()
