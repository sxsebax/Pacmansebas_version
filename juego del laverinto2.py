from pygame import *


#clase padre para otros sprites
class GameSprite(sprite.Sprite):
 #constructor de clase
 def __init__(self, player_image, player_x, player_y, size_x, size_y):
     # Llamada al constructor de la clase (Sprite):
     sprite.Sprite.__init__(self)
     # cada sprite debe almacenar la propiedad de imagen
     self.image = transform.scale(image.load(player_image), (size_x, size_y))


     # cada sprite debe almacenar la propiedad rect - el rectángulo en donde está dibujado
     self.rect = self.image.get_rect()
     self.rect.x = player_x
     self.rect.y = player_y
 # el método que dibuja al personaje en la ventana
 def reset(self):
     window.blit(self.image, (self.rect.x, self.rect.y))




class Player(GameSprite):
 # el método en el cual el sprite es controlado por las teclas de flechas del teclado
 def __init__(self, player_image, player_x, player_y, size_x, size_y, player_x_speed,player_y_speed):
     # Llamada al constructor de la clase (Sprite):
     GameSprite.__init__(self, player_image, player_x, player_y,size_x, size_y)


     self.x_speed = player_x_speed
     self.y_speed = player_y_speed
 def update(self):
      ''' mueve al personaje aplicando la velocidad actual en las direcciones horizontal y vertical '''
      #primero el movimiento horizontal
      if packman.rect.x <= win_width-80 and packman.x_speed > 0 or packman.rect.x >= 0 and packman.x_speed < 0:
        self.rect.x += self.x_speed
      # si vamos detrás de una pared, nos pararemos frente a él
      platforms_touched = sprite.spritecollide(self, barriers, False)
      if self.x_speed > 0: #vamos a la derecha, el borde derecho del personaje aparece frente al borde izquierdo de la pared
          for p in platforms_touched:
              self.rect.right = min(self.rect.right, p.rect.left) #si se tocaron varias paredes al mismo tiempo, entonces el borde derecho es el mínimo posible
      elif self.x_speed < 0: #vamos a la izquierda, entonces colocamos el borde izquierdo del personaje frente al borde derecho de la pared
          for p in platforms_touched:
              self.rect.left = max(self.rect.left, p.rect.right) #si se tocaron varias paredes, entonces el borde izquierdo es el máximo
      if packman.rect.y <= win_height-80 and packman.y_speed > 0 or packman.rect.y >= 0 and packman.y_speed < 0:
       self.rect.y += self.y_speed
      # si vamos detrás de una pared, nos pararemos frente a él
      platforms_touched = sprite.spritecollide(self, barriers, False)
      if self.y_speed > 0: # yendo hacia abajo
          for p in platforms_touched:
              #Estamos comprobando cuál de las plataformas es la más alta de las que están debajo, alineando con esta, y luego la tomamos somo apoyo:
              self.rect.bottom = min(self.rect.bottom, p.rect.top)
      elif self.y_speed < 0: #yendo hacia arriba
          for p in platforms_touched:
              self.rect.top = max(self.rect.top, p.rect.bottom) #alineando el borde superior contra los bordes inferiores de las paredes que se tocaron




# Crear una ventana
win_width = 700
win_height = 500
display.set_caption("Laberinto")
window = display.set_mode((win_width, win_height))
back = (119, 210, 223)# establecer el color según el esquema de color RGB


#creando un grupo de paredes
barriers = sprite.Group()


# crear imágenes de las paredes
w1 = GameSprite('platform2.png',win_width / 2 - win_width / 3, win_height / 2, 300, 50)
w2 = GameSprite('platform2_v.png', 370, 100, 50, 400)


# añadiendo paredes al grupo
barriers.add(w1)
barriers.add(w2)


# crear sprites
packman = Player('hero.png', 5, win_height - 80, 80, 80, 0, 0)
monster = GameSprite('cyborg.png', win_width - 80, 180, 80, 80)
final_sprite = GameSprite('pac-1.png', win_width - 85, win_height - 100, 80, 80)


#la variable responsable de cómo terminó el juego
finish = False
# ciclo del juego
run = True
while run:
 # el ciclo se activa cada 0,05 segundos
 time.delay(50)


 for e in event.get():
      if e.type == QUIT:
          run = False
      elif e.type == KEYDOWN:
          if e.key == K_LEFT:
              packman.x_speed = -5
          elif e.key == K_RIGHT:
              packman.x_speed = 5
          elif e.key == K_UP :
              packman.y_speed = -5
          elif e.key == K_DOWN :
              packman.y_speed = 5
      elif e.type == KEYUP:
          if e.key == K_LEFT :
              packman.x_speed = 0
          elif e.key == K_RIGHT:
              packman.x_speed = 0
          elif e.key == K_UP:
              packman.y_speed = 0
          elif e.key == K_DOWN:
              packman.y_speed = 0
 if not finish:
   window.fill(back)# rellenar la ventana con color
   # dibujar objetos
   # w1.reset()
   # w2.reset()
   barriers.draw(window)
  
   monster.reset()
   final_sprite.reset()
   packman.reset()
   # activar el movimiento
   packman.update()
   # Comprobar la colisión del personaje con el enemigo y las paredes
   if sprite.collide_rect(packman, monster):
       finish = True
       # calcular la relación de aspecto
       img = image.load('game-over_1.png')
       d = img.get_width() // img.get_height()
       window.fill((255, 255, 255))
       window.blit(transform.scale(img, (win_height * d, win_height)), (90, 0))


   if sprite.collide_rect(packman, final_sprite):
       finish = True
       img = image.load('thumb.jpg')
       window.fill((255, 255, 255))
       window.blit(transform.scale(img, (win_width, win_height)), (0, 0))


 display.update()
