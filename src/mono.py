import pygame

class Mono:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.velocidad = 5
        
        # Tamaño del sprite del mono
        self.ancho_mono = 120
        self.alto_mono = 120
        
        # 1. Cargar la imagen original
        self.imagen_original = None
        try:
            self.imagen_original = pygame.image.load("assets/images/mono_el_hueso.png").convert_alpha()
            self.imagen_original = pygame.transform.scale(self.imagen_original, (self.ancho_mono, self.alto_mono))
        except pygame.error:
            try:
                self.imagen_original = pygame.image.load("../assets/images/mono_el_hueso.png").convert_alpha()
                self.imagen_original = pygame.transform.scale(self.imagen_original, (self.ancho_mono, self.alto_mono))
            except pygame.error:
                print("¡Ojo! No se encontró 'mono_el_hueso.png'.")

        if self.imagen_original:
            # 2. Crear la versión FLIP
            self.imagen_volteada = pygame.transform.flip(self.imagen_original, True, False)
            self.imagen_actual = self.imagen_original
            
            self.rect = self.imagen_actual.get_rect()
            self.rect.topleft = (self.x, self.y)
        else:
            self.imagen_volteada = None
            self.imagen_actual = None

        # Variables de animación
        self.ultimo_cambio = pygame.time.get_ticks()
        self.usando_original = True

    def manejar_movimiento(self):
        """Mueve al mono, bloquea los bordes de la pantalla y maneja la animación"""
        teclas = pygame.key.get_pressed()
        se_movio = False
        
        # Movimiento con límites automáticos
        if teclas[pygame.K_LEFT] or teclas[pygame.K_a]:
            self.x -= self.velocidad
            se_movio = True
            # LÍMITE IZQUIERDO: No permite pasar de 0
            if self.x < 0:
                self.x = 0
                
        if teclas[pygame.K_RIGHT] or teclas[pygame.K_d]:
            self.x += self.velocidad
            se_movio = True
            # LÍMITE DERECHO: Ventana (800) - Ancho del Mono (120) = 680
            if self.x > 800 - self.ancho_mono:
                self.x = 800 - self.ancho_mono
            
        # Actualizar posición del rectángulo (hitbox)
        if self.imagen_actual:
            self.rect.topleft = (self.x, self.y)

        # --- SISTEMA DE ANIMACIÓN ---
        if se_movio and self.imagen_original:
            tiempo_actual = pygame.time.get_ticks()
            
            if tiempo_actual - self.ultimo_cambio >= 150:
                if self.usando_original:
                    self.imagen_actual = self.imagen_volteada
                    self.usando_original = False
                else:
                    self.imagen_actual = self.imagen_original
                    self.usando_original = True
                
                self.ultimo_cambio = tiempo_actual

    def dibujar(self, ventana):
        """Dibuja la imagen actual del mono"""
        if self.imagen_actual:
            ventana.blit(self.imagen_actual, self.rect)