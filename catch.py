from pygame import *
init()

#create game window
window = display.set_mode((700, 500))
display.set_caption("Catchy catch go!")

#set scene background
background = transform.scale(image.load("background.png"), (700, 500))
clock = time.Clock()
FPS = 60
#creat 2 sprites and place them on the scene
sprite1 = transform.scale(image.load("sprite1.png"), (100, 100))
x1 = 100
y1 = 100

sprite2 = transform.scale(image.load("sprite2.png"), (100, 100))
x2 = 500
y2 = 100
y2hp = 110

font = pygame.font.SysFont("Arial", 36)
text_surface = font.render("Hello, Pygame!", True, (0, 0, 0))   
text_rect = text_surface.get_rect(center=(200, 150))


speed1 = 10
speed2 = 10

health = 100
GREEN = (0, 255, 0)
#handle "click on the "Close the window"" event 
game = True

while game:
    window.blit(background, (0, 0))
    window.blit(sprite1, (x1, y1))
    window.blit(sprite2, (x2, y2))

    clock.tick(FPS)

    keys_pressed = key.get_pressed()

    rect1 = Rect(x1, y1, 100, 100)
    rect2 = Rect(x2, y2, 100, 100)

    if rect1.colliderect(rect2):
        speed2 -= 1
        print(speed2)
        if speed2 <= 2:
            speed2 = 2
            screen.fill((255, 255, 255))  # White background
            screen.blit(text_surface, text_rect) 
            pygame.display.flip()

    for e in event.get():
        if e.type == QUIT:
            game = False

    if keys_pressed[K_DOWN] and y1 < 410:
        y1 += speed1
    if keys_pressed[K_UP] and y1 >0:
        y1 -= speed1

    if keys_pressed[K_s] and y2 < 410:
        y2 += speed2
    if keys_pressed[K_w] and y2 > 0:
        y2 -= speed2

    if keys_pressed[K_RIGHT] and x1 < 600:
        x1 += speed1
    if keys_pressed[K_LEFT] and x1 > 0:
        x1 -= speed1

    if keys_pressed[K_d] and x2 < 600:
        x2 += speed2
    if keys_pressed[K_a] and x2 > 0:
        x2 -= speed2
    
    display.update()    
