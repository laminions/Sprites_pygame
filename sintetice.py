class Personaje:

    def __init__(self):
        self.NOMBRE = "nombre por defecto"
        self.TIPO = "tipo por defecto"

    def Cantar(self):
        print("El personaje llamado " + self.NOMBRE + " canta.")

class Druida(Personaje):

    def __init__(self, nombre, nivel):
        self.NOMBRE = nombre
        self.TIPO = "DRUIDA"
        self.NIVEL_DRUIDA = nivel

    def InventarPocion(self):
        print("El druida llamado " + self.NOMBRE + " inventa una poción.")
pygamix = Druida("Pygamix", 5)
pygamix.Cantar()
pygamix.InventarPocion()

# definicion de la clase vehiculo
class Vehiculo:

    # Constructor de la clase Vehiculo
    def __init__(self, matricula, color, numeroPuertas):
        self.MATRICULA = matricula
        self.COLOR = color
        self.NUMERO = numeroPuertas
        self.AVANZA = False
        print("Construcción de un vehículo : " + self.MATRICULA)

    # Metodo Avanzar
    def Avanzar(self):
        self.AVANZA = True
        print(self.MATRICULA + " avanza.")

    # Metodo Detenerse
    def Detenerse(self):
        self.AVANZA = False
        print(self.MATRICULA + " se detiene.")


# Construcción de una primera instancia
vehiculo1 = Vehiculo("AR123", "rojo", 3)

# Construcción de una segunda instancia
vehiculo2 = Vehiculo("FR456", "verde", 5)

# El primer vehículo avanza
vehiculo1.Avanzar()

# El primer vehículo se detiene
vehiculo1.Detenerse()

def update(self):
    self.rect.x += self.DESPLAZAMIENTO

    if self.rect.x >= 320:
        self.rect.x = 320
        self.DESPLAZAMIENTO = -3

    elif self.rect.x <= 0:
        self.rect.x = 0
        self.DESPLAZAMIENTO = 3

# ----------------
#
# clase CUADRADO
#
# ----------------

class CUADRADO(pygame.sprite.Sprite):

        def __init__(self):
            pygame.sprite.Sprite.__init__(self)

        self.image = pygame.Surface((80, 80))
        self.image.fill(COLOR_ROJO)

        self.rect = self.image.get_rect()
        self.rect.x = 200
        self.rect.y = 200

        self.DESPLAZAMIENTO = 3

def update(self):
        self.rect.x += self.DESPLAZAMIENTO

        if self.rect.x >= 320:
            self.rect.x = 320
            self.DESPLAZAMIENTO = -3

        elif self.rect.x <= 0:
            self.rect.x = 0
            self.DESPLAZAMIENTO = 3

#-----------------
# Código
# ----------------

pygame.init()

screen = pygame.display.set_mode((400, 400))

background = pygame.Surface(screen.get_size())
background = pygame.Surface(screen.get_size())

background.fill(COLOR_AZUL)

screen.blit(background, (0, 0))

pygame.display.set_caption("El cuadrado que rebota")

reloj = pygame.time.Clock()

XX = 300
DESPLAZAMIENTO = 3

all_sprites = pygame.sprite.Group()

cuadrado = CUADRADO()

all_sprites.add(cuadrado)

while 1:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()

    all_sprites.clear(screen, background)
    all_sprites.update()
    all_sprites.draw(screen)

    pygame.display.flip()