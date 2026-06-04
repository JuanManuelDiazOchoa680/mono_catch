import pygame
import sys
from fondo_partida import comenzar_partida

pygame.init()
pygame.font.init()
pygame.mixer.init()

ventana = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Mono Catch")

# Colores
MARRON_TIERRA = (101, 67, 33)
BLANCO = (255, 255, 255)
VERDE_BOTON = (34, 139, 34)
VERDE_HOVER = (50, 205, 50)
GRIS = (150, 150, 150)
ROJO_SALIR = (200, 50, 50)

# Cargar el fondo de la selva
ANCHO_SELVA = 800
ALTO_SELVA = 550
try:
    fondo = pygame.image.load("assets/images/selva.jpg")
    fondo = pygame.transform.scale(fondo, (ANCHO_SELVA, ALTO_SELVA))
except pygame.error:
    try:
        fondo = pygame.image.load("../assets/images/selva.jpg")
        fondo = pygame.transform.scale(fondo, (ANCHO_SELVA, ALTO_SELVA))
    except pygame.error:
        fondo = None

# Cargar PNG del Título
try:
    img_titulo = pygame.image.load("assets/images/mono titulo.png").convert_alpha()
    img_titulo = pygame.transform.scale(img_titulo, (550, 300))
except pygame.error:
    try:
        img_titulo = pygame.image.load("../assets/images/mono titulo.png").convert_alpha()
        img_titulo = pygame.transform.scale(img_titulo, (550, 300))
    except pygame.error:
        print("¡Ojo! No se encontró 'mono titulo.png'. Se usará texto de respaldo.")
        img_titulo = None

# Cargar botón PNG para salir
try:
    img_salir = pygame.image.load("assets/images/salir.png").convert_alpha()
    img_salir = pygame.transform.scale(img_salir, (100, 100))
except pygame.error:
    try:
        img_salir = pygame.image.load("../assets/images/salir.png").convert_alpha()
        img_salir = pygame.transform.scale(img_salir, (100, 100))
    except pygame.error:
        img_salir = None

def mostrar_menu():
    fuente_titulo = pygame.font.SysFont("Arial", 60, bold=True)
    fuente_botones = pygame.font.SysFont("Arial", 35, bold=True)
    fuente_ajustes = pygame.font.SysFont("Arial", 25, bold=True)

    btn_jugar = pygame.Rect(300, 300, 200, 60)
    btn_ajustes = pygame.Rect(300, 400, 200, 60)
    rect_salir_png = pygame.Rect(20, 20, 50, 50)

    vol_musica = 0.5
    vol_sfx = 0.5
    pygame.mixer.music.set_volume(vol_musica)

    estado = "menu_principal"
    reloj = pygame.time.Clock()

    while True:
        pos_mouse = pygame.mouse.get_pos()
        
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                if estado == "menu_principal":
                    
                    # === AL DAR CLIC EN EL BOTÓN JUGAR ===
                    if btn_jugar.collidepoint(pos_mouse):
                        # 1. Intentamos cargar tu soundtrack en MP3 desde assets/sounds/
                        try:
                            pygame.mixer.music.load("assets/sounds/soundtrack_mono.mp3") # Asegúrate de que se llame así o cambia el nombre
                            pygame.mixer.music.set_volume(vol_musica)
                            pygame.mixer.music.play(-1) # ¡El -1 activa el bucle infinito!
                        except pygame.error:
                            try:
                                pygame.mixer.music.load("../assets/sounds/soundtrack_mono.mp3")
                                pygame.mixer.music.set_volume(vol_musica)
                                pygame.mixer.music.play(-1)
                            except pygame.error:
                                print("¡Ojo! No se pudo cargar el archivo 'soundtrack_mono.mp3'.")

                        # 2. Arranca la partida pasándole los datos
                        comenzar_partida(ventana, fondo, vol_musica, vol_sfx)
                        pygame.display.set_caption("Mono Catch") 

                    if btn_ajustes.collidepoint(pos_mouse):
                        estado = "pantalla_ajustes"
                    
                    if rect_sanity_check := rect_salir_png.collidepoint(pos_mouse):
                        pygame.quit()
                        sys.exit()

                elif estado == "pantalla_ajustes":
                    btn_volver = pygame.Rect(300, 490, 200, 50)
                    if btn_volver.collidepoint(pos_mouse):
                        estado = "menu_principal"

                    if 300 <= pos_mouse[0] <= 500 and 260 <= pos_mouse[1] <= 280:
                        vol_musica = (pos_mouse[0] - 300) / 200
                        pygame.mixer.music.set_volume(vol_musica)
                    
                    if 300 <= pos_mouse[0] <= 500 and 360 <= pos_mouse[1] <= 380:
                        vol_sfx = (pos_mouse[0] - 300) / 200

        # --- DIBUJO ---
        ventana.fill(MARRON_TIERRA)
        if fondo:
            ventana.blit(fondo, (0, 0))

        if estado == "menu_principal":
            if img_titulo:
                rect_tit_img = img_titulo.get_rect(center=(400, 140))
                ventana.blit(img_titulo, rect_tit_img)
            else:
                txt_titulo = fuente_titulo.render("MONO CATCH", True, BLANCO)
                ventana.blit(txt_titulo, txt_titulo.get_rect(center=(400, 140)))

            color_jugar = VERDE_HOVER if btn_jugar.collidepoint(pos_mouse) else VERDE_BOTON
            pygame.draw.rect(ventana, color_jugar, btn_jugar, border_radius=10)
            txt_jugar = fuente_botones.render("JUGAR", True, BLANCO)
            ventana.blit(txt_jugar, txt_jugar.get_rect(center=btn_jugar.center))

            color_ajustes = VERDE_HOVER if btn_ajustes.collidepoint(pos_mouse) else VERDE_BOTON
            pygame.draw.rect(ventana, color_ajustes, btn_ajustes, border_radius=10)
            txt_ajustes = fuente_botones.render("AJUSTES", True, BLANCO)
            ventana.blit(txt_ajustes, txt_ajustes.get_rect(center=btn_ajustes.center))

            if img_salir:
                ventana.blit(img_salir, (20, 20))
            else:
                pygame.draw.rect(ventana, ROJO_SALIR, rect_salir_png, border_radius=5)

        elif estado == "pantalla_ajustes":
            txt_tit_ajustes = fuente_titulo.render("AJUSTES", True, BLANCO)
            ventana.blit(txt_tit_ajustes, txt_tit_ajustes.get_rect(center=(400, 100)))

            txt_musica = fuente_ajustes.render(f"Volumen Música: {int(vol_musica * 100)}%", True, BLANCO)
            ventana.blit(txt_musica, (300, 220))
            pygame.draw.rect(ventana, GRIS, (300, 260, 200, 20), border_radius=5)
            pygame.draw.rect(ventana, VERDE_HOVER, (300, 260, int(vol_musica * 200), 20), border_radius=5)

            txt_sfx = fuente_ajustes.render(f"Volumen SFX: {int(vol_sfx * 100)}%", True, BLANCO)
            ventana.blit(txt_sfx, (300, 320))
            pygame.draw.rect(ventana, GRIS, (300, 360, 200, 20), border_radius=5)
            pygame.draw.rect(ventana, VERDE_HOVER, (300, 360, int(vol_sfx * 200), 20), border_radius=5)

            btn_volver = pygame.Rect(300, 470, 200, 50)
            color_volver = VERDE_HOVER if btn_volver.collidepoint(pos_mouse) else VERDE_BOTON
            pygame.draw.rect(ventana, color_volver, btn_volver, border_radius=10)
            txt_volver = fuente_ajustes.render("VOLVER", True, BLANCO)
            ventana.blit(txt_volver, txt_volver.get_rect(center=btn_volver.center))

        pygame.display.flip()
        reloj.tick(60)

if __name__ == "__main__":
    mostrar_menu()