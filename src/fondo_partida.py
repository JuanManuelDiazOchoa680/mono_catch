import pygame
import sys
from mono import Mono
from bananas import Banana, actualizar_bananas

def comenzar_partida(ventana, fondo, volumen_musica, volumen_sfx):
    pygame.font.init()

    # Fuentes para el marcador y las estadísticas de Game Over
    fuente_UI = pygame.font.SysFont("Arial", 30, bold=True)
    fuente_stats = pygame.font.SysFont("Arial", 25, bold=True)

    pygame.display.set_caption("Partida - Mono Catch")

    ANCHO_SELVA = 800
    ALTO_SELVA = 550
    POS_X = 0  
    POS_Y = 0  

    # --- CARGAR PNGs DE INTERFAZ Y GAME OVER ---
    # CORREGIDO: Ahora carga 'game over.png' en vez del título del menú
    try:
        img_game_over = pygame.image.load("assets/images/game over.png").convert_alpha()
        img_game_over = pygame.transform.scale(img_game_over, (500, 300))
    except pygame.error:
        try:
            img_game_over = pygame.image.load("../assets/images/game over.png").convert_alpha()
            img_game_over = pygame.transform.scale(img_game_over, (500, 300))
        except pygame.error:
            img_game_over = None

    # Botón Salir al Menú (Durante la partida abajo a la derecha)
    try:
        img_salir_partida = pygame.image.load("assets/images/salir.png").convert_alpha()
        img_salir_partida = pygame.transform.scale(img_salir_partida, (100, 100))
    except pygame.error:
        try:
            img_salir_partida = pygame.image.load("../assets/images/salir.png").convert_alpha()
            img_salir_partida = pygame.transform.scale(img_salir_partida, (100, 100))
        except pygame.error:
            img_salir_partida = None

    # Botones PNG para la pantalla de Game Over
    try:
        img_reiniciar = pygame.image.load("assets/images/reiniciar.png").convert_alpha()
        img_reiniciar = pygame.transform.scale(img_reiniciar, (220, 150))
    except pygame.error:
        try:
            img_reiniciar = pygame.image.load("../assets/images/reiniciar.png").convert_alpha()
            img_reiniciar = pygame.transform.scale(img_reiniciar, (220, 150))
        except pygame.error:
            img_reiniciar = None

    try:
        img_volver_menu = pygame.image.load("assets/images/salir.png").convert_alpha()
        img_volver_menu = pygame.transform.scale(img_volver_menu, (220, 150))
    except pygame.error:
        try:
            img_volver_menu = pygame.image.load("../assets/images/salir.png").convert_alpha()
            img_volver_menu = pygame.transform.scale(img_volver_menu, (220, 150))
        except pygame.error:
            img_volver_menu = None

    # --- CARGAR EFECTO DE SONIDO (CATCH) ---
    try:
        sonido_catch = pygame.mixer.Sound("assets/sounds/catch.mp3")
        sonido_catch.set_volume(volumen_sfx) # Aplica el volumen configurado en el menú
    except pygame.error:
        try:
            sonido_catch = pygame.mixer.Sound("../assets/sounds/catch.mp3")
            sonido_catch.set_volume(volumen_sfx)
        except pygame.error:
            print("¡Ojo! No se pudo cargar el sonido 'catch.mp3'.")
            sonido_catch = None

    # Rectángulos para detectar los clics en la pantalla
    rect_btn_salir_partida = pygame.Rect(700, 530, 100, 100) # Ubicado abajo a la derecha en la franja marrón
    rect_btn_reiniciar = pygame.Rect(290, 350, 220, 150)
    rect_btn_volver = pygame.Rect(290, 410, 220, 150)

    # --- FUNCIÓN INTERNA PARA DETECTAR / REINICIAR TODAS LAS VARIABLES ---
    def inicializar_juego():
        return Mono(380, 470), [], pygame.time.get_ticks(), 2000, 0, 5, pygame.time.get_ticks(), 0, True

    mono_personaje, lista_bananas, ultimo_tiempo_banana, intervalo_aparicion, puntos, vidas, tiempo_inicial, tiempo_final_guardado, juego_activo = inicializar_juego()

    # Capa oscura transparente para el fondo al perder
    capa_oscura = pygame.Surface((800, 600))
    capa_oscura.fill((0, 0, 0))
    capa_oscura.set_alpha(150) 

    reloj = pygame.time.Clock()
    partida_corriendo = True

    while partida_corriendo:
        pos_mouse = pygame.mouse.get_pos()
        
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                if juego_activo:
                    # Si toca el botón de salir abajo a la derecha durante la partida
                    if rect_btn_salir_partida.collidepoint(pos_mouse):
                        pygame.mixer.music.stop()
                        return "regresar"
                else:
                    # LÓGICA DE CLICS EN GAME OVER
                    # 1. Clic en Reiniciar Partida
                    if rect_btn_reiniciar.collidepoint(pos_mouse):
                        pygame.mixer.music.stop()
                        try:
                            pygame.mixer.music.load("assets/sounds/soundtrack_mono.mp3")
                            pygame.mixer.music.set_volume(volumen_musica)
                            pygame.mixer.music.play(-1)
                        except pygame.error:
                            try:
                                pygame.mixer.music.load("../assets/sounds/soundtrack_mono.mp3")
                                pygame.mixer.music.set_volume(volumen_musica)
                                pygame.mixer.music.play(-1)
                            except pygame.error:
                                pass
                        
                        # Reseteamos el estado completo para iniciar limpio
                        mono_personaje, lista_bananas, ultimo_tiempo_banana, intervalo_aparicion, puntos, vidas, tiempo_inicial, tiempo_final_guardado, juego_activo = inicializar_juego()

                    # 2. Clic en Volver al Menú Principal
                    if rect_btn_volver.collidepoint(pos_mouse):
                        pygame.mixer.music.stop()
                        return "regresar"
                
        # --- 1. ACTUALIZAR MECÁNICAS ---
        if juego_activo:
            mono_personaje.manejar_movimiento()
            
            ultimo_tiempo_banana, perdidas = actualizar_bananas(
                lista_bananas, ANCHO_SELVA, POS_X, POS_Y, ALTO_SELVA, 
                ultimo_tiempo_banana, intervalo_aparicion
            )
            
            vidas -= perdidas
            if vidas <= 0:
                vidas = 0
                juego_activo = False 
                tiempo_final_guardado = (pygame.time.get_ticks() - tiempo_inicial) // 1000
                
                # --- REPRODUCIR MP3 DE GAME OVER ---
                try:
                    pygame.mixer.music.load("assets/sounds/game over.mp3")
                    pygame.mixer.music.set_volume(volumen_musica)
                    pygame.mixer.music.play(0) 
                except pygame.error:
                    try:
                        pygame.mixer.music.load("../assets/sounds/game over.mp3")
                        pygame.mixer.music.set_volume(volumen_musica)
                        pygame.mixer.music.play(0)
                    except pygame.error:
                        print("¡Ojo! No se pudo reproducir 'game over.mp3'.")
            
            # Colisiones Mono - Bananas
            for banana in lista_bananas[:]:
                if mono_personaje.imagen_actual and mono_personaje.rect.colliderect(banana.rect):
                    puntos += 1              
                    lista_bananas.remove(banana) 
                    
                    # === REPRODUCIR EFECTO CATCH ===
                    if sonido_catch:
                        sonido_catch.play()
                        sonido_catch.play()
                        sonido_catch.play()
                        sonido_catch.play()

        # --- 2. DIBUJO ---
        ventana.fill((101, 67, 33)) # Fondo marrón base
        
        if fondo:
            ventana.blit(fondo, (POS_X, POS_Y))
        else:
            pygame.draw.rect(ventana, (34, 139, 34), (POS_X, POS_Y, ANCHO_SELVA, ALTO_SELVA))
            
        for banana in lista_bananas:
            banana.dibujar(ventana)
            
        mono_personaje.dibujar(ventana)
        
        # Interfaz de Usuario: Puntos arriba a la derecha, Vidas arriba a la izquierda
        texto_puntos = fuente_UI.render(f"Puntos: {puntos}", True, (255, 255, 255))
        texto_vidas = fuente_UI.render(f"Vidas: {vidas}", True, (255, 50, 50))
        ventana.blit(texto_puntos, (800 - 160, 20))
        ventana.blit(texto_vidas, (20, 20))
        
        # Dibujar botón de salir abajo a la derecha si la partida está en curso
        if juego_activo and img_salir_partida:
            ventana.blit(img_salir_partida, rect_btn_salir_partida.topleft)
        
        # --- PANTALLA DE GAME OVER ---
        if not juego_activo:
            ventana.blit(capa_oscura, (0, 0))
            
            if img_game_over:
                rect_go = img_game_over.get_rect(center=(400, 140))
                ventana.blit(img_game_over, rect_go)
            else:
                fuente_GO = pygame.font.SysFont("Arial", 60, bold=True)
                txt_go = fuente_GO.render("GAME OVER", True, (255, 0, 0))
                ventana.blit(txt_go, txt_go.get_rect(center=(400, 140)))
                
            txt_puntos_finales = fuente_stats.render(f"Puntos Totales: {puntos}", True, (255, 255, 255))
            txt_tiempo = fuente_stats.render(f"Tiempo Aguantado: {tiempo_final_guardado} segundos", True, (255, 255, 255))
            
            ventana.blit(txt_puntos_finales, txt_puntos_finales.get_rect(center=(400, 280)))
            ventana.blit(txt_tiempo, txt_tiempo.get_rect(center=(400, 320)))
            
            # Dibujar el botón PNG de reiniciar
            if img_reiniciar:
                ventana.blit(img_reiniciar, rect_btn_reiniciar.topleft)
            else:
                pygame.draw.rect(ventana, (34, 139, 34), rect_btn_reiniciar, border_radius=5)
                txt_re = fuente_stats.render("REINICIAR", True, (255, 255, 255))
                ventana.blit(txt_re, txt_re.get_rect(center=rect_btn_reiniciar.center))
                
            # Dibujar el botón PNG de volver al menú
            if img_volver_menu:
                ventana.blit(img_volver_menu, rect_btn_volver.topleft)
            else:
                pygame.draw.rect(ventana, (200, 50, 50), rect_btn_volver, border_radius=5)
                txt_vo = fuente_stats.render("VOLVER AL MENU", True, (255, 255, 255))
                ventana.blit(txt_vo, txt_vo.get_rect(center=rect_btn_volver.center))
            
        pygame.display.flip()
        reloj.tick(60)