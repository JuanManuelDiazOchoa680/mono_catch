import pygame
import random

class Banana:
    def __init__(self, ancho_selva, pos_x_selva, pos_y_selva):
        self.ancho_selva = ancho_selva
        self.pos_x_selva = pos_x_selva
        
        self.ancho = 90
        self.alto = 90
        
        self.x = random.randint(self.pos_x_selva, self.pos_x_selva + self.ancho_selva - self.ancho)
        self.y = pos_y_selva - self.alto
        
        self.velocidad = random.randint(3, 6)
        
        try:
            self.imagen = pygame.image.load("assets/images/banana_el_hueso.png").convert_alpha()
            self.imagen = pygame.transform.scale(self.imagen, (self.ancho, self.alto))
        except pygame.error:
            try:
                self.imagen = pygame.image.load("../assets/images/banana_el_hueso.png").convert_alpha()
                self.imagen = pygame.transform.scale(self.imagen, (self.ancho, self.alto))
            except pygame.error:
                print("¡Ojo! No se encontró 'banana_el_hueso.png'.")
                self.imagen = None
        
        self.rect = pygame.Rect(self.x, self.y, self.ancho, self.alto)

    def caer(self):
        self.y += self.velocidad
        self.rect.topleft = (self.x, self.y)

    def dibujar(self, ventana):
        if self.imagen:
            ventana.blit(self.imagen, self.rect)
        else:
            AMARILLO = (255, 223, 0)
            pygame.draw.rect(ventana, AMARILLO, self.rect)

# --- FUNCIÓN GLOBAL MODIFICADA ---
def actualizar_bananas(lista_bananas, ancho_selva, x_selva, y_selva, alto_selva, ultimo_tiempo, intervalo):
    tiempo_actual = pygame.time.get_ticks()
    bananas_perdidas = 0  # Contamos cuántas bananas tocaron el suelo en este frame
    
    if tiempo_actual - ultimo_tiempo >= intervalo:
        lista_bananas.append(Banana(ancho_selva, x_selva, y_selva))
        ultimo_tiempo = tiempo_actual
        
    for banana in lista_bananas[:]:
        banana.caer()
        # Si la banana pasa el límite inferior de la selva
        if banana.y > y_selva + alto_selva:
            lista_bananas.remove(banana)
            bananas_perdidas += 1 # Sumamos una banana perdida
            
    return ultimo_tiempo, bananas_perdidas