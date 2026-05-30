

"""
membuat pingpong
bagian 1 = membuat player , mengerakkan player
bagian 2 = menyelesaikan dengan sempurna
"""


#menghubungkan modul
import pygame
pygame.init()

#membuat variabel global
lebar_scene = 1000
tinggi_scene = 500
judul_scene = "Ping Pong"
GAME_RUN = True
GAME_FINISH = False

#membuat variabel aset/musik dan gambar
Ball = "files for pingpong\Ball.png"
Background = "files for pingpong\Board.png"
player1 = "files for pingpong\Computer.png"
player2 = "files for pingpong\Player.png"
scoreboard = "files for pingpong\ScoreBar.png"
Background_music = "files for pingpong\Mice on Venus.mp3"
scoreboard = "files for pingpong\ScoreBar.png"

#membuat scene
scene = pygame.display.set_mode((lebar_scene, tinggi_scene))
FPS = pygame.time.Clock()
belakang = pygame.transform.scale(
    pygame.image.load(Background), (lebar_scene, tinggi_scene)
)

#membuat musik
pygame.mixer.init()
pygame.mixer.music.load(Background_music)
pygame.mixer.music.play()

#membuat tulisan
pygame.font.init()
FONT1 = pygame.font.SysFont("impact", 50)
LOSE = FONT1.render("YOU LOSE", True, (255,255,255))

#membuat kelas
class GameSprite(pygame.sprite.Sprite):
   def __init__(self, gambar, x, y, lebar, tinggi, kecepatan):
       super().__init__()
       self.lebar = lebar
       self.tinggi = tinggi
       self.image = pygame.transform.scale(
           pygame.image.load(gambar), (self.lebar, self.tinggi))   
       self.speed = kecepatan
       self.rect = self.image.get_rect()
       self.rect.x = x
       self.rect.y = y
   def reset(self):
       scene.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
   def update_kiri(self): #metoda untuk pergerakan
       tombol = pygame.key.get_pressed()
       #jika tombol atas
       if tombol[pygame.K_w] and self.rect.y>0:
           self.rect.y -= self.speed
       #jika tombol bawah
       if tombol[pygame.K_s] and self.rect.y<tinggi_scene-self.tinggi:
           self.rect.y += self.speed
   def update_kanan(self): #metoda untuk pergerakan
       tombol = pygame.key.get_pressed()
       #jika tombol atas
       if tombol[pygame.K_UP] and self.rect.y>0:
           self.rect.y -= self.speed
       #jika tombol bawah
       if tombol[pygame.K_DOWN] and self.rect.y<tinggi_scene-self.tinggi:
           self.rect.y += self.speed

#membuat sprite atau objek kelas
player_kiri = Player(player1, 10, 10, 50, 100, 20)
player_kanan = Player(player2, lebar_scene -65, 10, 50, 100, 20)
Ball = GameSprite(Ball, lebar_scene/2, tinggi_scene/2, 50, 50, 10)
speed_ballx = Ball.speed
speed_bally = Ball.speed

#membuat game loop
while GAME_RUN:
    #event handle pada umumnya
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            GAME_RUN = False
    if GAME_FINISH == False:
        scene.blit(belakang, (0, 0))
        player_kiri.reset()
        player_kanan.reset()
        player_kiri.update_kiri()
        player_kanan.update_kanan()
        #Ball movement
        Ball.reset()
        Ball.rect.x += speed_ballx
        Ball.rect.y += speed_bally
        #Ball restricton
        if Ball.rect.y < 0:
            speed_bally *= -1
        if Ball.rect.y > tinggi_scene - Ball.tinggi:
            speed_bally *= -1    
        #pantulan jika kena player
        if (pygame.sprite.collide_rect(player_kiri, Ball) or    
            pygame.sprite.collide_rect(player_kanan, Ball) ):
            speed_ballx *= -1
        #Lose
        if Ball.rect.x <0-Ball.lebar or Ball.rect.x > lebar_scene:
            scene.blit(LOSE, (50, 150))
            GAME_FINISH = True


    #bagian penting
    FPS.tick(60)
    pygame.display.update()    