import pygame


class Game:
    def __init__(self, screen_width: int = 800, screen_height: int = 600, fps: int = 60,
                 lives: int = 3, bullets: int = 0, nivel: int = 1, font_size: int = 24):
        
        # Inicializar pygame y subsistemas necesarios
        pygame.init()
        if not pygame.font.get_init():
            pygame.font.init()

        # Resoluciones y FPS
        self.Screen_width = screen_width
        self.screen_height = screen_height
        self.FPS = fps

        # Ventana / ventana principal
        self.Window = pygame.display.set_mode((self.Screen_width, self.screen_height))
        # Opcional: poner título
        pygame.display.set_caption("Space Invader")

        # Fuentes
        # Usamos None para la fuente por defecto del sistema y font_size por defecto
        try:
            self.Font = pygame.font.Font(None, font_size)
        except Exception:
            # Fallback a SysFont si hay problemas cargando la fuente por defecto
            self.Font = pygame.font.SysFont(None, font_size)

        # Juego / Estado
        self.lives = lives
        self.bullets = bullets
        self.Nivel = nivel

        # Clock y contador de frames
        self.clock = pygame.time.Clock()
        self.Contador = 0  # contador de frames

    def tick(self):
        """Actualizar el contador de frames y mantener el FPS deseado.
        Llamar en el loop principal: game.tick()
        """
        self.clock.tick(self.FPS)
        self.Contador += 1

    def escape(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return True
            else:
                return False
    
    def over(self):
        if self.lives <= 0:
            self.count = 0
            while True:
                self.clock.tick(self.FPS)
                lost_label = self.font.render('GAME OVER',  1, (255,255,255))
                self.window.blit(lost_label, ((self.WIDTH-lost_label.get_width())/2, (self.HEIGTH-lost_label.get_height())/2))
                pygame.display.update()
                self.count += 1
                if self.count == self.FPS*3:
                    break
            return True
        else:
            return False

        def reload_bullet(self, bullet):
            self.bullets = bullet

        def draw_HUD(self):
            offset = 0
            lives_label = self.font.render(f'Lives: {self.lives}', 1, (255,255,255))
            level_label = self.font.render(f'Level: {self.level}', 1, (255,255,255))
            self.window.blit(lives_label, (10, 10))
            self.window.blit(level_label, (self.WIDTH-level_label.get_width()-10, 10))
            for i in range(self.bullets):
                offset += self.bullet_img.get_width() 
                self.window.blit(self.bullet_img, (self.WIDTH - offset, self.HEIGHT - 50))

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE]:
            if game.bullets > 0:
                game.bullets -= 1
                print("¡Pum! Quedan {} balas.".format(game.bullets))
            else:
                print("¡No quedan balas!")

        update_HUD()

        if game.over():
            running = False

        if game.escape():
            running = False

    pygame.quit()
    sys.exit()    